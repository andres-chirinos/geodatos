---
type: "Service"
title: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
description: "Servicio geográfico lapaz.sit_alt (Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
  - "wfs"
  - "wms"
sources:
  - id: "directorio"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json"
    title: "Directorio de geoservidores de Bolivia (descubrir/directorio.json)"
  - id: "ows"
    resource: "http://sitservicios.lapaz.bo/ows38.jsp"
    title: "Endpoint OGC OWS de lapaz.sit_alt"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    alt_label:
      - "lapaz.sit_alt"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/servicios-ogc-bolivia"
    - predicate: "skos:exactMatch"
      ref: "geodatos:catalogo/services/lapaz_sit_alt"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catalog.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "http://sitservicios.lapaz.bo/ows38.jsp?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "http://sitservicios.lapaz.bo/ows38.jsp?service=WMS&request=GetCapabilities"
---

# Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)

Servicio institucional identificado como `lapaz.sit_alt` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `http://sitservicios.lapaz.bo/ows38.jsp` (HTTP (sin descriptor data-service Layer 2 por requerir HTTPS))[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 413.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (descubrir/directorio.json) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json`).
[^ows]: Endpoint OGC OWS de lapaz.sit_alt (`http://sitservicios.lapaz.bo/ows38.jsp`).
