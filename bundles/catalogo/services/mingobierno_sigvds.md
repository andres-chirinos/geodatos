---
type: "Service"
title: "SIG-VDS en Gobierno"
description: "Servicio geográfico mingobierno.sigvds (SIG-VDS en Gobierno) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://sig-vds.mingobierno.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de mingobierno.sigvds"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "SIG-VDS en Gobierno"
    alt_label:
      - "mingobierno.sigvds"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      ref: "geodatos:mingobierno_sigvds/"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/catalog.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://sig-vds.mingobierno.gob.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://sig-vds.mingobierno.gob.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# SIG-VDS en Gobierno

Servicio institucional identificado como `mingobierno.sigvds` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://sig-vds.mingobierno.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 8.
- **Bundles hermanos:** `geodatos:mingobierno_sigvds/`.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de mingobierno.sigvds (`https://sig-vds.mingobierno.gob.bo/geoserver/ows`).
