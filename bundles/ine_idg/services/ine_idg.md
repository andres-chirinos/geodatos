---
type: "Service"
title: "Infraestructura de Datos Geoestadísticos del INE"
description: "Servicio geográfico ine.idg (Infraestructura de Datos Geoestadísticos del INE) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://gsn.ine.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de ine.idg"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Infraestructura de Datos Geoestadísticos del INE"
    alt_label:
      - "ine.idg"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/servicios-ogc-bolivia"
    - predicate: "skos:exactMatch"
      ref: "geodatos:catalogo/services/ine_idg"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/catalog.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://gsn.ine.gob.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://gsn.ine.gob.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Infraestructura de Datos Geoestadísticos del INE

Servicio institucional identificado como `ine.idg` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://gsn.ine.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 330.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (descubrir/directorio.json) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json`).
[^ows]: Endpoint OGC OWS de ine.idg (`https://gsn.ine.gob.bo/geoserver/ows`).
