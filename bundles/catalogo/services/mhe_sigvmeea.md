---
type: "Service"
title: "Sistema de Información Geográfica (SIG) del Viceministerio de Electricidad y Energías Renovables"
description: "Servicio geográfico mhe.sigvmeea (Sistema de Información Geográfica (SIG) del Viceministerio de Electricidad y Energías Renovables) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "directorio"
    resource: "/classifications/geoservidores_bolivia.csv"
    title: "Directorio de geoservidores de Bolivia"
  - id: "ows"
    resource: "http://sigvmeea.hidrocarburos.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de mhe.sigvmeea"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema de Información Geográfica (SIG) del Viceministerio de Electricidad y Energías Renovables"
    alt_label:
      - "mhe.sigvmeea"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "http://sigvmeea.hidrocarburos.gob.bo/geoserver/ows"
      publisher:
        name: "Sistema de Información Geográfica (SIG) del Viceministerio de Electricidad y Energías Renovables"
---

# Sistema de Información Geográfica (SIG) del Viceministerio de Electricidad y Energías Renovables

Servicio institucional identificado como `mhe.sigvmeea` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `http://sigvmeea.hidrocarburos.gob.bo/geoserver/ows` (HTTP (sin descriptor data-service Layer 2 por requerir HTTPS))[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de mhe.sigvmeea (`http://sigvmeea.hidrocarburos.gob.bo/geoserver/ows`).
