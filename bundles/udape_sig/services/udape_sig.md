---
type: "Service"
title: "SIG UDAPE"
description: "Servicio geográfico udape.sig (SIG UDAPE) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://sigudape.udape.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de udape.sig"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "SIG UDAPE"
    alt_label:
      - "udape.sig"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/servicios-ogc-bolivia"
    - predicate: "skos:exactMatch"
      ref: "geodatos:catalogo/services/udape_sig"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/catalog.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://sigudape.udape.gob.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://sigudape.udape.gob.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# SIG UDAPE

Servicio institucional identificado como `udape.sig` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://sigudape.udape.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 10.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (descubrir/directorio.json) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json`).
[^ows]: Endpoint OGC OWS de udape.sig (`https://sigudape.udape.gob.bo/geoserver/ows`).
