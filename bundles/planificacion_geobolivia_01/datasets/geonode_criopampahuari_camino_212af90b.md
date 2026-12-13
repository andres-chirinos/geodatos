---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Caminos, Bolivia"
description: "Información geoespacial de los caminos que se hallan en la cuenca del río Pampa Huari. Información obtenida del Viceministerio de Recursos Hídricos y Riego a enero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_camino_212af90b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_camino_212af90b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_camino_212af90b/metadata.json"
    title: "Metadatos de geonode:criopampahuari_camino_212af90b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_camino_212af90b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Caminos, Bolivia"
    alt_label:
      - "geonode:criopampahuari_camino_212af90b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_camino_212af90b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_camino_212af90b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 646883
      sha256: "ecfe2bb806b6e008c38bbaa25f760e4a3e494ecda4d6d65529d19193a5855861"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_camino_212af90b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2079817
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_camino_212af90b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 271175
      sha256: "287647d146df3c477ecab1ce867e1bc01e60b69057dd45f4de9e10b0531b65fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_camino_212af90b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_camino_212af90b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_camino_212af90b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.016841, -19.752337, -65.641076, -19.256747]
---

# Plan Director Cuenca Río Pampa Huari - Caminos, Bolivia

Información geoespacial de los caminos que se hallan en la cuenca del río Pampa Huari. Información obtenida del Viceministerio de Recursos Hídricos y Riego a enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_camino_212af90b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_camino_212af90b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_camino_212af90b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3112
- **Extensión WGS84:** `[-66.016841, -19.752337, -65.641076, -19.256747]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_camino_212af90b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_camino_212af90b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_camino_212af90b`).
[^metadata]: Metadatos de geonode:criopampahuari_camino_212af90b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_camino_212af90b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_camino_212af90b/datapackage.json`).
