---
type: "Dataset"
title: "Ecorregiones Pronóstico del Tiempo, Bolivia (2020)"
description: "Información geospacial de las coberturas de las ecorregiones para ser aplicado para el pronóstico del tiempo en el territorio nacional, estas son: Altiplano, Cordillera, Valles, Chaco, Chiquitania, Yungas, Subandino, Norte Integrado, información obtenida del Viceministerio de Defensa Civil a septie…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clima_ecoregiones_total_6dc3966a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_clima_ecoregiones_total_6dc3966a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clima_ecoregiones_total_6dc3966a/metadata.json"
    title: "Metadatos de geonode:clima_ecoregiones_total_6dc3966a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clima_ecoregiones_total_6dc3966a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ecorregiones Pronóstico del Tiempo, Bolivia (2020)"
    alt_label:
      - "geonode:clima_ecoregiones_total_6dc3966a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_clima_ecoregiones_total_6dc3966a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clima_ecoregiones_total_6dc3966a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2477348
      sha256: "6f0a6f9b753ee70397d66180f14cd72429c58e4ec124c0979ec7f6b867374455"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clima_ecoregiones_total_6dc3966a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7587748
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clima_ecoregiones_total_6dc3966a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 454205
      sha256: "bde79303ee506eec86f2269a503dddffdbab26e40c205cdedd0f13be8fcad084"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clima_ecoregiones_total_6dc3966a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clima_ecoregiones_total_6dc3966a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clima_ecoregiones_total_6dc3966a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643061, -22.902959, -57.453238, -9.666018]
---

# Ecorregiones Pronóstico del Tiempo, Bolivia (2020)

Información geospacial de las coberturas de las ecorregiones para ser aplicado para el pronóstico del tiempo en el territorio nacional, estas son: Altiplano, Cordillera, Valles, Chaco, Chiquitania, Yungas, Subandino, Norte Integrado, información obtenida del Viceministerio de Defensa Civil a septiembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:clima_ecoregiones_total_6dc3966a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_clima_ecoregiones_total_6dc3966a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clima_ecoregiones_total_6dc3966a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-69.643061, -22.902959, -57.453238, -9.666018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clima_ecoregiones_total_6dc3966a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_clima_ecoregiones_total_6dc3966a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clima_ecoregiones_total_6dc3966a`).
[^metadata]: Metadatos de geonode:clima_ecoregiones_total_6dc3966a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clima_ecoregiones_total_6dc3966a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clima_ecoregiones_total_6dc3966a/datapackage.json`).
