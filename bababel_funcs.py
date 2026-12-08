"""مولّد تلقائياً — مكتبة bababel لـ APL.

مكتبة bababel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bababel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BABABEL_FUNCS = {
    "بابابيل_بابابيل_اب_بابابيل_اب": "bababel.bababel_app.BababelApp",
    "بابابيل_بوبليشير_بوبليشير_بوبليشير": "bababel.publisher.publisher.Publisher",
    "بابابيل_بوبليشير_بوبليشير_بوبليشير_بوبليش": "bababel.publisher.publisher.Publisher.publish",
    "بابابيل_بوبليشير_بوبليشير_بوبليشير_يكستشانج": "bababel.publisher.publisher.Publisher.exchange",
    "بابابيل_تاسك_تاسك_تاسك": "bababel.task.task.Task",
    "بابابيل_تاسك_تاسك_تاسك_سيند": "bababel.task.task.Task.send",
    "بابابيل_تاسك_تاسك_تاسك_شغّل": "bababel.task.task.Task.run",
    "بابابيل_داتاكلاسيس_كويوي_رد_نداء_بيند_كويوي_رد_نداء_بيند": "bababel.dataclasses.queue_callback_bind.QueueCallbackBind",
    "بابابيل_رابيتمق_رابيتمق_كلينت_رابيت_MQ_كلينت": "bababel.rabbitmq.rabbitmq_client.RabbitMQClient",
    "بابابيل_رابيتمق_رابيتمق_كلينت_رابيت_MQ_كلينت_كونيكت": "bababel.rabbitmq.rabbitmq_client.RabbitMQClient.connect",
    "بابابيل_رابيتمق_رابيتمق_كونيكتيون_رابيت_MQ_كونيكتيون": "bababel.rabbitmq.rabbitmq_connection.RabbitMQConnection",
    "بابابيل_رابيتمق_رابيتمق_كونيكتيون_رابيت_MQ_كونيكتيون_باسيك_استهلك": "bababel.rabbitmq.rabbitmq_connection.RabbitMQConnection.basic_consume",
    "بابابيل_رابيتمق_رابيتمق_كونيكتيون_رابيت_MQ_كونيكتيون_بدء_كونسومينج": "bababel.rabbitmq.rabbitmq_connection.RabbitMQConnection.start_consuming",
    "بابابيل_رابيتمق_رابيتمق_كونيكتيون_رابيت_MQ_كونيكتيون_بروسيس_يفينتس": "bababel.rabbitmq.rabbitmq_connection.RabbitMQConnection.process_events",
    "بابابيل_رابيتمق_رابيتمق_كونيكتيون_رابيت_MQ_كونيكتيون_بوبليش": "bababel.rabbitmq.rabbitmq_connection.RabbitMQConnection.publish",
    "بابابيل_رابيتمق_رابيتمق_كونيكتيون_رابيت_MQ_كونيكتيون_ديكلار_يكستشانج": "bababel.rabbitmq.rabbitmq_connection.RabbitMQConnection.declare_exchange",
    "بابابيل_رابيتمق_رابيتمق_كونيكتيون_رابيت_MQ_كونيكتيون_كويوي_ديكلار": "bababel.rabbitmq.rabbitmq_connection.RabbitMQConnection.queue_declare",
    "بابابيل_كونسومير_كونسومير_كونسومير": "bababel.consumer.consumer.Consumer",
    "بابابيل_كونسومير_كونسومير_كونسومير_بدء": "bababel.consumer.consumer.Consumer.start",
    "بابابيل_كونسومير_كونسومير_كونسومير_ديكلار_بيند": "bababel.consumer.consumer.Consumer.declare_bind",
    "بابابيل_وتيلس_وتيلس_قاموس_إلى_بايتات": "bababel.utils.utils.dict_to_bytes",
    "بابابيل_يكسيبتيونس_أساس_بابابيل_خطأ_بابابيل_خطأ": "bababel.exceptions.base_bababel_error.BababelError",
    "بابابيل_يكسيبتيونس_أساس_بابابيل_خطأ_تاسك_خطأ": "bababel.exceptions.base_bababel_error.TaskError",
}

BABABEL_CONSTS = {
}

IMPORT_MODULES = ['bababel', 'bababel.bababel_app', 'bababel.consumer.consumer', 'bababel.dataclasses.queue_callback_bind', 'bababel.exceptions.base_bababel_error', 'bababel.publisher.publisher', 'bababel.rabbitmq.rabbitmq_client', 'bababel.rabbitmq.rabbitmq_connection', 'bababel.task.task', 'bababel.utils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:bababel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BABABEL_HELP = [
    "# bababel - مكتبة bababel للغة APL",
]

_BABABEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bababel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BABABEL_CONSTS:
        return BABABEL_CONSTS[word]
    if word in BABABEL_FUNCS:
        return BABABEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BABABEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BABABEL_TOKEN.sub(_bababel_replace, text)
