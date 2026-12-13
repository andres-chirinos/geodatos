---
type: "Service"
title: "Sistema de información de plantas de generación distribuida de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
description: "Servicio geográfico aetn.generacion_distribuida (Sistema de información de plantas de generación distribuida de la Autoridad de Fiscalización de Electricidad y Energía Nuclear) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://rpx.aetn.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de aetn.generacion_distribuida"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema de información de plantas de generación distribuida de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
    alt_label:
      - "aetn.generacion_distribuida"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://rpx.aetn.gob.bo/geoserver/ows"
      publisher:
        name: "Sistema de información de plantas de generación distribuida de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
---

# Sistema de información de plantas de generación distribuida de la Autoridad de Fiscalización de Electricidad y Energía Nuclear

Servicio institucional identificado como `aetn.generacion_distribuida` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://rpx.aetn.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de aetn.generacion_distribuida (`https://rpx.aetn.gob.bo/geoserver/ows`).
