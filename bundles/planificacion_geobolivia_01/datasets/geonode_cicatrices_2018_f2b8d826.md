---
type: "Dataset"
title: "Cicatrices de quemas del año (2018)"
description: "Información muestra las cicatrices de quemas, elaboradda por la Fundación Amigos de la Naturaleza. (2020). Capas ráster de la detección de área Quemas para Bolivia del producto MCD64A1 a partir de imágenes MODIS [500m] desde 2001 a 2019. Bolivia [Disponible en: http://incendios.fan-bo.org/ Satrifo/…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2018_f2b8d826"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2018_f2b8d826)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2018_f2b8d826/metadata.json"
    title: "Metadatos de geonode:cicatrices_2018_f2b8d826 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2018_f2b8d826/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cicatrices de quemas del año (2018)"
    alt_label:
      - "geonode:cicatrices_2018_f2b8d826"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2018_f2b8d826"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2018_f2b8d826/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 344455
      sha256: "13009ffb74d3e9598698d1e350d8d77b4ff071ee2735bf964c58dae952f34e62"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2018_f2b8d826/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3717174
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2018_f2b8d826/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 365702
      sha256: "f3a09a7f317f685bfc6bb1e7faf78792a3f4c72da03c2dfdddbdebc6cc26c138"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2018_f2b8d826/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2018_f2b8d826/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2018_f2b8d826/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.529785, -22.867188, -57.717285, -9.727539]
---

# Cicatrices de quemas del año (2018)

Información muestra las cicatrices de quemas, elaboradda por la Fundación Amigos de la Naturaleza. (2020). Capas ráster de la detección de área Quemas para Bolivia del producto MCD64A1 a partir de imágenes MODIS [500m] desde 2001 a 2019. Bolivia [Disponible en: http://incendios.fan-bo.org/ Satrifo/mapa-interactivo/ ].

## Ficha técnica

- **Capa original:** `geonode:cicatrices_2018_f2b8d826`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2018_f2b8d826`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2018_f2b8d826)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7799
- **Extensión WGS84:** `[-69.529785, -22.867188, -57.717285, -9.727539]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2018_f2b8d826/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2018_f2b8d826) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2018_f2b8d826`).
[^metadata]: Metadatos de geonode:cicatrices_2018_f2b8d826 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2018_f2b8d826/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2018_f2b8d826/datapackage.json`).
