---
type: "Dataset"
title: "Proyectos en Ejecución"
description: "La capa de proyectos en ejecución del sector de electricidad y energías renovables en Bolivia, comprende una serie de iniciativas diseñadas para fortalecer y expandir la infraestructura energética del país. Estos proyectos incluyen la construcción y modernización de plantas generadoras de energía,…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_en_ejecucion_1ijua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_en_ejecucion_1ijua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_en_ejecucion_1ijua/metadata.json"
    title: "Metadatos de infospie:layer_proyectos_en_ejecucion_1ijua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_en_ejecucion_1ijua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos en Ejecución"
    alt_label:
      - "infospie:layer_proyectos_en_ejecucion_1ijua"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_en_ejecucion_1ijua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_en_ejecucion_1ijua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5242
      sha256: "ba56a05a75c120ed5f06e55cbd5c13ab3bbc17d8d7eb8074a67952102d1bf6f0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_en_ejecucion_1ijua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4226
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_en_ejecucion_1ijua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21518
      sha256: "7bca6d8b4eb56af94cf36a9f1482f55564ffc84522a429db584a13c9e361fd4e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_en_ejecucion_1ijua/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_en_ejecucion_1ijua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_en_ejecucion_1ijua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.758728, -22.4301, -63.130089, -16.74246]
---

# Proyectos en Ejecución

La capa de proyectos en ejecución del sector de electricidad y energías renovables en Bolivia, comprende una serie de iniciativas diseñadas para fortalecer y expandir la infraestructura energética del país. Estos proyectos incluyen la construcción y modernización de plantas generadoras de energía, tanto convencionales como renovables, y la ampliación de la red de transmisión y distribución.

## Ficha técnica

- **Capa original:** `infospie:layer_proyectos_en_ejecucion_1ijua`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_en_ejecucion_1ijua`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_en_ejecucion_1ijua)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-67.758728, -22.4301, -63.130089, -16.74246]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_en_ejecucion_1ijua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_en_ejecucion_1ijua) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_en_ejecucion_1ijua`).
[^metadata]: Metadatos de infospie:layer_proyectos_en_ejecucion_1ijua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_en_ejecucion_1ijua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_en_ejecucion_1ijua/datapackage.json`).
