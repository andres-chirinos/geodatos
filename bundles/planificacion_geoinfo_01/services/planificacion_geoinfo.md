---
type: "Service"
title: "Sistema GeoInfo del Ministerio de Planificación"
description: "Servicio geográfico planificacion.geoinfo (Sistema GeoInfo del Ministerio de Planificación) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "directorio"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json"
    title: "Directorio de geoservidores de Bolivia (descubrir/directorio.json)"
  - id: "ows"
    resource: "https://geoinfo.planificacion.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de planificacion.geoinfo"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-13T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema GeoInfo del Ministerio de Planificación"
    alt_label:
      - "planificacion.geoinfo"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/servicios-ogc-bolivia"
    - predicate: "skos:exactMatch"
      ref: "geodatos:catalogo/services/planificacion_geoinfo"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/catalog.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
---

# Sistema GeoInfo del Ministerio de Planificación

Servicio institucional identificado como `planificacion.geoinfo` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoinfo.planificacion.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 450.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (descubrir/directorio.json) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json`).
[^ows]: Endpoint OGC OWS de planificacion.geoinfo (`https://geoinfo.planificacion.gob.bo/geoserver/ows`).
