---
type: "Service"
title: "Geoportal del Sistema Único de Información de la Tierra (SUNIT) del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
description: "Servicio geográfico mdryt.sunit (Geoportal del Sistema Único de Información de la Tierra (SUNIT) del Ministerio de Desarrollo Rural y Tierras (MDRyT)) registrado en el catálogo geodatos de Bolivia."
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
    resource: "http://geoportal.vicetierras.gob.bo:8080/geoserver/ows"
    title: "Endpoint OGC OWS de mdryt.sunit"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Geoportal del Sistema Único de Información de la Tierra (SUNIT) del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    alt_label:
      - "mdryt.sunit"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "http://geoportal.vicetierras.gob.bo:8080/geoserver/ows"
      publisher:
        name: "Geoportal del Sistema Único de Información de la Tierra (SUNIT) del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
---

# Geoportal del Sistema Único de Información de la Tierra (SUNIT) del Ministerio de Desarrollo Rural y Tierras (MDRyT)

Servicio institucional identificado como `mdryt.sunit` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `http://geoportal.vicetierras.gob.bo:8080/geoserver/ows` (HTTP (sin descriptor data-service Layer 2 por requerir HTTPS))[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de mdryt.sunit (`http://geoportal.vicetierras.gob.bo:8080/geoserver/ows`).
