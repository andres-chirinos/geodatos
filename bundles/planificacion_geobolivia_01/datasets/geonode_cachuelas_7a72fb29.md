---
type: "Dataset"
title: "Cachuelas del Estado Plurinacional de Bolivia (2016)"
description: "Información geoespacial de la distribución de las Cachuelas en los principales afluentes del territorio nacional. Son obstáculos que se encuentran en diferentes lugares de los rios perfudicando la navegación de un sector a otro, elaborado y digitalizado por Servicio Nacional de Hidrografia Naval, I…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cachuelas_7a72fb29"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cachuelas_7a72fb29)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cachuelas_7a72fb29/metadata.json"
    title: "Metadatos de geonode:cachuelas_7a72fb29 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cachuelas_7a72fb29/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cachuelas del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:cachuelas_7a72fb29"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cachuelas_7a72fb29"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cachuelas_7a72fb29/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4357
      sha256: "2fc2974eb38537ff3627f131aec3e3a0f2f17a922f0d17d16b9f838174fd9030"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cachuelas_7a72fb29/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9197
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cachuelas_7a72fb29/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19354
      sha256: "aac7a91dfb800c33724def54ba5a146f4c94d849577eb251280f5115375b8e7c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cachuelas_7a72fb29/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cachuelas_7a72fb29/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cachuelas_7a72fb29/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.683931, -14.342025, -62.913834, -9.962108]
---

# Cachuelas del Estado Plurinacional de Bolivia (2016)

Información geoespacial de la distribución de las Cachuelas en los principales afluentes del territorio nacional. Son obstáculos que se encuentran en diferentes lugares de los rios perfudicando la navegación de un sector a otro, elaborado y digitalizado por Servicio Nacional de Hidrografia Naval, Instituto Geográfico Militar – IGM Bolivia, información actualizada.

## Ficha técnica

- **Capa original:** `geonode:cachuelas_7a72fb29`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cachuelas_7a72fb29`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cachuelas_7a72fb29)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-67.683931, -14.342025, -62.913834, -9.962108]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cachuelas_7a72fb29/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cachuelas_7a72fb29) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cachuelas_7a72fb29`).
[^metadata]: Metadatos de geonode:cachuelas_7a72fb29 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cachuelas_7a72fb29/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cachuelas_7a72fb29/datapackage.json`).
