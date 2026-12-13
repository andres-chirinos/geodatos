---
type: "Dataset"
title: "Carp habitantes ciudad"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carp_habitantes_ciudad_23ce5077"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_carp_habitantes_ciudad_23ce5077)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_habitantes_ciudad_23ce5077/metadata.json"
    title: "Metadatos de geonode:carp_habitantes_ciudad_23ce5077 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_habitantes_ciudad_23ce5077/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Carp habitantes ciudad"
    alt_label:
      - "geonode:carp_habitantes_ciudad_23ce5077"
      - "geodatosbolivia_planificacion_geobolivia_geonode_carp_habitantes_ciudad_23ce5077"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carp_habitantes_ciudad_23ce5077/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12168
      sha256: "c10c963510ccf4b83706b9368b63ae764d5266c9c21917d7a53a98c0fa91358e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carp_habitantes_ciudad_23ce5077/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45185
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carp_habitantes_ciudad_23ce5077/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27175
      sha256: "74a8b96a7cdf53c17a9f35fd94bf9d9a2b71bf95843090e19fc1eeb2c9e8d57c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_habitantes_ciudad_23ce5077/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_habitantes_ciudad_23ce5077/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_habitantes_ciudad_23ce5077/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.55507, -21.565661, -57.70963, -16.28362]
---

# Carp habitantes ciudad

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:carp_habitantes_ciudad_23ce5077`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_carp_habitantes_ciudad_23ce5077`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carp_habitantes_ciudad_23ce5077)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 143
- **Extensión WGS84:** `[-63.55507, -21.565661, -57.70963, -16.28362]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_habitantes_ciudad_23ce5077/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_carp_habitantes_ciudad_23ce5077) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carp_habitantes_ciudad_23ce5077`).
[^metadata]: Metadatos de geonode:carp_habitantes_ciudad_23ce5077 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_habitantes_ciudad_23ce5077/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_habitantes_ciudad_23ce5077/datapackage.json`).
