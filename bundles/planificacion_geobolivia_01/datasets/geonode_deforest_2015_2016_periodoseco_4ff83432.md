---
type: "Dataset"
title: "Deforest 2015 2016 periodoseco"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_deforest_2015_2016_periodoseco_4ff83432"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_deforest_2015_2016_periodoseco_4ff83432)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_deforest_2015_2016_periodoseco_4ff83432/metadata.json"
    title: "Metadatos de geonode:deforest_2015_2016_periodoseco_4ff83432 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_deforest_2015_2016_periodoseco_4ff83432/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Deforest 2015 2016 periodoseco"
    alt_label:
      - "geonode:deforest_2015_2016_periodoseco_4ff83432"
      - "geodatosbolivia_planificacion_geobolivia_geonode_deforest_2015_2016_periodoseco_4ff83432"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_deforest_2015_2016_periodoseco_4ff83432/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9673637
      sha256: "6feb68a1aa2c055527e42007b64c0a74a9f0c55cd5a54eab24664b181177350c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_deforest_2015_2016_periodoseco_4ff83432/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31876135
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_deforest_2015_2016_periodoseco_4ff83432/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1680672
      sha256: "a050569709339f5d8c5055708ed9290355f21847e7a9980176f403a20dae7192"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_deforest_2015_2016_periodoseco_4ff83432/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_deforest_2015_2016_periodoseco_4ff83432/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_deforest_2015_2016_periodoseco_4ff83432/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.561549, -22.681333, -57.672714, -9.835401]
---

# Deforest 2015 2016 periodoseco

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:deforest_2015_2016_periodoseco_4ff83432`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_deforest_2015_2016_periodoseco_4ff83432`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_deforest_2015_2016_periodoseco_4ff83432)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35919
- **Extensión WGS84:** `[-69.561549, -22.681333, -57.672714, -9.835401]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_deforest_2015_2016_periodoseco_4ff83432/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_deforest_2015_2016_periodoseco_4ff83432) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_deforest_2015_2016_periodoseco_4ff83432`).
[^metadata]: Metadatos de geonode:deforest_2015_2016_periodoseco_4ff83432 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_deforest_2015_2016_periodoseco_4ff83432/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_deforest_2015_2016_periodoseco_4ff83432/datapackage.json`).
