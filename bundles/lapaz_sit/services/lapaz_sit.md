---
type: "Service"
title: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
description: "Servicio geográfico lapaz.sit (Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz) registrado en el catálogo geodatos de Bolivia."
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
    resource: "http://sitservicios.lapaz.bo/geoserver/ows"
    title: "Endpoint OGC OWS de lapaz.sit"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-21T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    alt_label:
      - "lapaz.sit"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/servicios-ogc-bolivia"
    - predicate: "skos:exactMatch"
      ref: "geodatos:catalogo/services/lapaz_sit"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catalog.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "http://sitservicios.lapaz.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "http://sitservicios.lapaz.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz

Servicio institucional identificado como `lapaz.sit` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `http://sitservicios.lapaz.bo/geoserver/ows` (HTTP (sin descriptor data-service Layer 2 por requerir HTTPS))[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 308.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (descubrir/directorio.json) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json`).
[^ows]: Endpoint OGC OWS de lapaz.sit (`http://sitservicios.lapaz.bo/geoserver/ows`).
