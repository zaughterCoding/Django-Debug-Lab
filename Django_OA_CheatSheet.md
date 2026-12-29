# Django OA · 故障速查

先核对请求与期望，再看最后一个指向业务文件的 traceback。通过 HTTP 响应后，再查实际写入的记录。下面按现象索引。

| 现象 | 检查 | 例子 |
|---|---|---|
| 字段存在却返回 400 | 请求格式 | JSON 用 `json.loads(request.body)`，表单用 `request.POST.get("name")`，DRF 用 `request.data` |
| 识别不到用户 | 头与查询串 | `request.headers.get("X-Agent")` 与 `request.GET.get("agent")` 来源不同 |
| 类型比较报错 | 查询串是文本 | `int(request.GET.get("page", 1))`，捕获 ValueError 后检查边界 |
| PATCH 清空原值 | 缺失、null、空串 | `"bio" in data` 能区分未传与显式传空 |
| True 当作 1 | bool 是 int 子类 | 严格 JSON 整数可用 `type(value) is int` |
| 返回 200 而需要 201 | 创建响应 | `JsonResponse(payload, status=201)` |
| Model 无法编码 | 构造嵌套字典 | `{"id": row.pk, "title": row.title}`，避免把敏感字段全部暴露 |
| QuerySet 无法编码 | 转换为基本类型 | `list(rows.values("id", "title"))` |
| 顶层是数组 | 原生 JsonResponse | `JsonResponse(items, safe=False)` |
| 返回字符串而非对象 | 重复编码 | JsonResponse 已负责 JSON 编码 |
| DoesNotExist | 缺失对象 | `rows.filter(pk=pk).first()` 取不到为 None，get 则抛异常 |
| 更新后数据没变 | 持久化 | `item.save(update_fields=["stock"])`，再用 refresh_from_db 验证 |
| 重复记录 | 唯一约束 | `obj, created = Model.objects.get_or_create(...)` |
| 多个过滤条件互相覆盖 | 连续过滤 | `rows = rows.filter(...)` 保留已有筛选 |
| 模糊匹配错误 | OR 与 AND | `Q(name__icontains=q) \| Q(note__icontains=q)`，同一次 filter 中多个关键字是 AND |
| 单日查不到 | 闭区间 | `day__gte=lo, day__lte=hi` 或 DateField 用 `day__range=(lo, hi)` |
| 多状态 | Lookup | `status__in=["open", "sent"]`，排除集合用 exclude |
| 排序不稳定 | 次级键 | `order_by(Lower("name"), "id")`，Lower 来自 django.db.models.functions |
| 分页少一页 | 上取整 | `(total + size - 1) // size`，偏移为 `(page - 1) * size` |
| 外键类型不符 | 实例与主键 | `author=member` 或 `author_id=member.pk` |
| 关联查重 | 一对多 JOIN | `rows.filter(lines__product__name__icontains=q).distinct()` |
| 金额变成记录数 | 统计函数 | Count 计数，Sum 求和，`Sum("quantity", default=0)` 处理空集 |
| 分组汇总不对 | 聚合粒度 | `values("product_id").annotate(total=Sum(F("quantity") * F("product__price")))` |
| DRF 校验失效 | 输入与输出 | `s = Form(data=request.data)` → `s.is_valid(raise_exception=True)` → `s.save()` → `Response(s.data)` |
| DRF 列表或更新 | 实例与参数 | `Form(rows, many=True)` 或 `Form(obj, data=request.data, partial=True)` |
| 部分写入 | 事务边界 | 异常应离开 `with transaction.atomic():` 再转换为错误响应。事务本身不能解决并发库存竞争 |
| 时区或金额误差 | 边界与舍入 | 保留 UTC offset。金额用整数分或 Decimal 的 ROUND_HALF_UP |
| 看不懂题面 | 业务词 | inclusive 含端点，grace period 宽限期，shortfall 缺口，withhold 扣留，persist 持久化，omit 省略 |

## Questions for the assistant

- Which input does this view read, and how does it differ from the test request?
- What is the actual type of this value at the response boundary?
- Which existing helper implements a similar conversion?
- Which assertion distinguishes the response from the persisted state?
