---
type: "Service"
title: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (1)"
description: "Servicio geográfico mmaya.siarh_1 (Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (1)) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://sig01.siarh.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de mmaya.siarh_1"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (1)"
    alt_label:
      - "mmaya.siarh_1"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://sig01.siarh.gob.bo/geoserver/ows"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (1)"
---

# Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (1)

Servicio institucional identificado como `mmaya.siarh_1` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://sig01.siarh.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de mmaya.siarh_1 (`https://sig01.siarh.gob.bo/geoserver/ows`).
