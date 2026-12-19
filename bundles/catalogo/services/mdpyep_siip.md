---
type: "Service"
title: "Sistema Integrado de Información Productiva (SIIP) del Ministerio de Desarrollo Productivo y Economía Plural"
description: "Servicio geográfico mdpyep.siip (Sistema Integrado de Información Productiva (SIIP) del Ministerio de Desarrollo Productivo y Economía Plural) registrado en el catálogo geodatos de Bolivia."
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
    resource: "http://siip.produccion.gob.bo:8080/geoserver/ows"
    title: "Endpoint OGC OWS de mdpyep.siip"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema Integrado de Información Productiva (SIIP) del Ministerio de Desarrollo Productivo y Economía Plural"
    alt_label:
      - "mdpyep.siip"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "http://siip.produccion.gob.bo:8080/geoserver/ows"
      publisher:
        name: "Sistema Integrado de Información Productiva (SIIP) del Ministerio de Desarrollo Productivo y Economía Plural"
---

# Sistema Integrado de Información Productiva (SIIP) del Ministerio de Desarrollo Productivo y Economía Plural

Servicio institucional identificado como `mdpyep.siip` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `http://siip.produccion.gob.bo:8080/geoserver/ows` (HTTP (sin descriptor data-service Layer 2 por requerir HTTPS))[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de mdpyep.siip (`http://siip.produccion.gob.bo:8080/geoserver/ows`).
