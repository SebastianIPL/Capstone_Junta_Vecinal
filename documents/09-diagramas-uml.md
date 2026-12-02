# 09. Diagramas UML y Flujos de Procesos

## 1. Diagrama de Casos de Uso
```mermaid
flowchart LR
  Res[Residente / Vecino] --> AU((CU-01: Iniciar sesión))
  Res --> CE((CU-02: Solicitar certificado))
  Res --> CD((CU-03: Descargar PDF/QR))
  Res --> ES((CU-04: Reservar espacio))
  Res --> AV((CU-05: Consultar avisos y cámaras))
  Res --> GP((CU-06: Solicitar apertura portón simulado))
  Res --> CH((CU-07: Chat privado con guardia))

  Dir[Directiva / Admin] --> AU
  Dir --> AR((CU-08: Validar residentes y certificados))
  Dir --> RE((CU-09: Resolver reservas))
  Dir --> PA((CU-10: Gestionar avisos, cámaras y portones))
  Dir --> AG((CU-11: Asignar / Retirar guardias))

  Gua[Guardia] --> AU
  Gua --> PC((CU-12: Aprobar / Rechazar accesos portón))
  Gua --> CH
```

## 2. Diagrama de Clases del Dominio (Core + Seguridad)
```mermaid
classDiagram
  class Resident {
    +BigInt id
    +String username
    +String email
    +String rut
    +String phone
    +String address
    +String role
    +Boolean is_active
    +clean()
    +get_full_name()
  }

  class CertificateRequest {
    +BigInt id
    +BigInt resident_id
    +String purpose
    +String address_proof
    +String status
    +UUID verification_code
    +DateTime issued_at
    +generate_pdf()
    +get_qr_code()
  }

  class CommunitySpace {
    +BigInt id
    +String name
    +String description
    +Integer capacity
    +String image
    +Boolean is_active
  }

  class SpaceReservation {
    +BigInt id
    +BigInt resident_id
    +BigInt space_id
    +DateTime start_time
    +DateTime end_time
    +String status
    +clean()
  }

  class Gate {
    +BigInt id
    +String name
    +String location
    +String phone_number
    +Boolean is_active
  }

  class GateAccessRequest {
    +BigInt id
    +BigInt resident_id
    +BigInt gate_id
    +BigInt resolved_by_id
    +String method
    +String status
    +DateTime created_at
  }

  class GuardConversation {
    +BigInt id
    +BigInt resident_id
    +BigInt guard_id
    +DateTime updated_at
  }

  class GuardMessage {
    +BigInt id
    +BigInt conversation_id
    +BigInt sender_id
    +Text content
    +DateTime created_at
  }

  Resident "1" --> "0..*" CertificateRequest : solicita
  Resident "1" --> "0..*" SpaceReservation : reserva
  CommunitySpace "1" --> "0..*" SpaceReservation : contiene
  Resident "1" --> "0..*" GateAccessRequest : pide_acceso
  Gate "1" --> "0..*" GateAccessRequest : recibe
  Resident "1" --> "0..*" GuardConversation : participa
  GuardConversation "1" --> "0..*" GuardMessage : contiene
```

## 3. Diagrama de Secuencia: Validación Anti-Solapamiento en Reservas
```mermaid
sequenceDiagram
  autonumber
  actor V as Vecino / Residente
  participant View as SpaceReservationView
  participant Form as SpaceReservationForm
  participant Model as SpaceReservation (clean)
  participant DB as PostgreSQL

  V->>View: POST /espacios/solicitar/ (space_id, start_time, end_time)
  View->>Form: is_valid()?
  Form->>Model: full_clean()
  Model->>DB: SELECT * FROM spaces_spacereservation WHERE space_id=:id AND overlap
  alt Existe colisión horaria
    DB-->>Model: Registro en conflicto
    Model-->>Form: ValidationError
    Form-->>View: Error de solapamiento
    View-->>V: Alerta visual sin guardar
  else Horario disponible
    DB-->>Model: 0 conflictos
    Model-->>Form: OK
    View->>DB: INSERT INTO spaces_spacereservation
    View-->>V: Reserva registrada
  end
```

## 4. Diagrama de Secuencia y Estados: Portón Simulado y Chat Privado
```mermaid
sequenceDiagram
  actor R as Residente
  participant UI as Portal Web
  participant D as Django
  participant DB as Base de Datos
  actor G as Guardia

  R->>UI: Elige portón y método SMS/Llamada simulado
  UI->>D: POST solicitud autenticada
  D->>DB: Verifica si existe solicitud PENDING
  alt Sin solicitud pendiente
    D->>DB: Guarda GateAccessRequest (status=PENDING)
    D-->>UI: Confirmación de simulación
    G->>D: Consulta bandeja de accesos
    D-->>G: Lista solicitudes pendientes
    G->>D: Aprueba o Rechaza solicitud
    D->>DB: Actualiza status y resolved_by
  else Solicitud duplicada
    D-->>UI: Aviso de solicitud ya pendiente
  end
```

```mermaid
stateDiagram-v2
  [*] --> PENDING: Crear solicitud simulada
  PENDING --> APPROVED: Aprobar (Guardia / Directiva)
  PENDING --> REJECTED: Rechazar (Guardia / Directiva)
  APPROVED --> [*]
  REJECTED --> [*]
```

---

## 5. Respaldo Gráfico en Alta Resolución (`docs/diagramas/`)

### 5.1 Casos de Uso UML
![Casos de Uso UML](diagramas/02_casos_de_uso_uml.png)

### 5.2 Diagrama de Clases Core
![Diagrama de Clases Core](diagramas/03_diagrama_clases_uml.png)

### 5.3 Secuencia Anti-Solapamiento en Reservas
![Secuencia Anti-Solapamiento](diagramas/04_secuencia_anti_solapamiento.png)

### 5.4 Flujo BPMN de Emisión de Certificados
![Flujo BPMN Certificados](diagramas/05_flujo_bpmn_certificados.png)

### 5.5 Flujos de Seguridad, Guardias, Portón Simulado y Chat Privado
* **Asignación de Guardias:**
  ![Asignación de Guardias](diagramas/06_flujo_asignacion_guardia.png)
* **Retiro de Cargo de Guardia:**
  ![Retiro de Cargo de Guardia](diagramas/09_flujo_retiro_guardia.png)
* **Solicitud de Apertura de Portón (Llamada / SMS Simulado):**
  ![Solicitud de Portón](diagramas/07_flujo_solicitud_porton.png)
* **Estados de Solicitud de Portón:**
  ![Estados Solicitud Portón](diagramas/11_estados_solicitud_porton.png)
* **Chat Privado Vecino–Guardia:**
  ![Chat Privado Vecino Guardia](diagramas/08_flujo_chat_vecino_guardia.png)
* **Modelo Relacional de Seguridad y Mensajería:**
  ![Modelo Relacional Seguridad](diagramas/10_modelo_relacional_seguridad.png)
