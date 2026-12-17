---
type: "Service"
title: "Observatorio de Frutos Amazónicos de la Asociación Boliviana Para la Investigación y Conservación de Ecosistemas Andino Amazónicos (ACEAA - Conservación Amazónica)"
description: "Servicio geográfico aceaa.frutos_amazonicos (Observatorio de Frutos Amazónicos de la Asociación Boliviana Para la Investigación y Conservación de Ecosistemas Andino Amazónicos (ACEAA - Conservación Amazónica)) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
  - "wfs"
  - "wms"
sources:
  - id: "directorio"
    resource: "/classifications/geoservidores_bolivia.csv"
    title: "Directorio de geoservidores de Bolivia"
  - id: "ows"
    resource: "https://geo.frutosamazonicos.org.bo/geoserver/ows"
    title: "Endpoint OGC OWS de aceaa.frutos_amazonicos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Observatorio de Frutos Amazónicos de la Asociación Boliviana Para la Investigación y Conservación de Ecosistemas Andino Amazónicos (ACEAA - Conservación Amazónica)"
    alt_label:
      - "aceaa.frutos_amazonicos"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://geo.frutosamazonicos.org.bo/geoserver/ows"
      publisher:
        name: "Observatorio de Frutos Amazónicos de la Asociación Boliviana Para la Investigación y Conservación de Ecosistemas Andino Amazónicos (ACEAA - Conservación Amazónica)"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://geo.frutosamazonicos.org.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://geo.frutosamazonicos.org.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Observatorio de Frutos Amazónicos de la Asociación Boliviana Para la Investigación y Conservación de Ecosistemas Andino Amazónicos (ACEAA - Conservación Amazónica)

Servicio institucional identificado como `aceaa.frutos_amazonicos` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geo.frutosamazonicos.org.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de aceaa.frutos_amazonicos (`https://geo.frutosamazonicos.org.bo/geoserver/ows`).
