---
type: "Dataset"
title: "Densidad pob"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_pob_846ab79d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_pob_846ab79d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_pob_846ab79d/metadata.json"
    title: "Metadatos de geonode:densidad_pob_846ab79d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_pob_846ab79d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Densidad pob"
    alt_label:
      - "geonode:densidad_pob_846ab79d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_densidad_pob_846ab79d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_pob_846ab79d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 94791
      sha256: "a0d9b6de45bb5a4a1169245d6860b241232359f01e3f2044e23df20b3ace58c2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_pob_846ab79d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 290701
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidad_pob_846ab79d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 104238
      sha256: "6a2eafff8ae6ea5bc2074ce012229ae1674d4352311a6bcfa6e7968c6da6a66c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_pob_846ab79d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_pob_846ab79d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_pob_846ab79d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.693227, -21.511627, -62.196032, -18.343916]
---

# Densidad pob

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:densidad_pob_846ab79d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_densidad_pob_846ab79d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_pob_846ab79d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 51
- **Extensión WGS84:** `[-65.693227, -21.511627, -62.196032, -18.343916]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_pob_846ab79d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidad_pob_846ab79d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidad_pob_846ab79d`).
[^metadata]: Metadatos de geonode:densidad_pob_846ab79d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_pob_846ab79d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidad_pob_846ab79d/datapackage.json`).
