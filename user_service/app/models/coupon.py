from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Date
from datetime import datetime, timezone
from core.db import Base

class Coupon(Base):
    __tablename__ = "coupons"
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, nullable=False)
    customer_code = Column(String(5), nullable=False)
    expiration_date = Column(Date, nullable=False)
    percentage_off = Column(Float, nullable=False)
    is_valid = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    incentive_percentage = Column(Float, nullable=False)
    used_at = Column(DateTime, nullable=True, default=None)
    amount = Column(Float, nullable=True, default=None)
"""
El payload recibido en el endpoint POST es de la forma:
users = [
    UserCluster(user_id='3323802600', cluster=0),
    UserCluster(user_id='3323802646', cluster=1)
]
cluster_t30_means = {0: 14.25, 1: 127.75}
number_of_coupons = 3
expiration_days = 4
percentage_off = 0.4
incentive_percentage = 0.8

Con el por cada usuario en users y los valores de su cluster corrrespondiente,
se creara un registro en la tabla ClusterMetrics con los siguientes campos:
- phone: user_id del usuario
- cluster: cluster del usuario
- cluster_t30_mean: valor de cluster_t30_means correspondiente al cluster del usuario
- number_of_coupons: valor recibido en el payload
- expiration_days: valor recibido en el payload
- percentage_off: valor recibido en el payload
- incentive_percentage: valor recibido en el payload

Por cada usuario crearemos cupones usando esos mismos valores. Y los enviaremos 
al usuario , cada cupon creado le corresponde a un usuario y debe tener un campo que indique
si es valido o no (is_valid), inicialmente todos los cupones seran validos.

El modelo Coupon debe tener los siguientes campos:
- id: Identificador unico del cupon (entero, llave primaria)
- code: Codigo unico del cupon (string, unico)
- phone: Telefono del usuario al que se le asigna el cupon (string, longitud 10)
- expiration_date: Fecha de expiracion del cupon (date)
- percentage_off: Porcentaje de descuento del cupon (float)
- is_valid: Indica si el cupon es valido o no (booleano, default True)
- created_at: Fecha de creacion del cupon (datetime, default fecha actual en UTC)
- updated_at: Fecha de ultima actualizacion del cupon (datetime, default fecha actual en UTC, se actualiza cada vez que se modifica el cupon)
- incentive_percentage: Porcentaje de incentivo del cupon (float)
- used_at: Fecha en que se uso el cupon (datetime, nullable, default None)


Despues en una interfaz los empleados validan tickets , si el ticket es valido 
se marca el cupon como usado (is_valid = False, used_at = fecha actual en UTC) y aplican el 
descuento al total del ticket.

Siempre se registra primero y despues se envian los cupones a los usuarios , si no se envian hacemos rollback

Agregar a la ui registrar ticket manual
"""
