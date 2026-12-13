---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - áreas Protegidas Departamentales, Bolivia"
description: "Información geoespacial relevante de Áreas Protegidas a nivel Departamental en la Cuenca del Plan Director del Río Grande, presenta 3 categorías: Parque Regional, Área Natural de Manejo Integrado y Monumento Natural. Dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_aps_departamental_1f0dab2a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criogrande_aps_departamental_1f0dab2a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_aps_departamental_1f0dab2a/metadata.json"
    title: "Metadatos de geonode:criogrande_aps_departamental_1f0dab2a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_aps_departamental_1f0dab2a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - áreas Protegidas Departamentales, Bolivia"
    alt_label:
      - "geonode:criogrande_aps_departamental_1f0dab2a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criogrande_aps_departamental_1f0dab2a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_aps_departamental_1f0dab2a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32308
      sha256: "2f9e17879beba570a67eab3399dcfe6188023f6ea727160872974e2166fefcdb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_aps_departamental_1f0dab2a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69407
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_aps_departamental_1f0dab2a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43176
      sha256: "fef6962a6366170f0b50ac96865363d68e42f57f16fb5ebd593d577bbc260957"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_aps_departamental_1f0dab2a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_aps_departamental_1f0dab2a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_aps_departamental_1f0dab2a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.448407, -19.402967, -63.084526, -17.866646]
---

# Plan Director de la Cuenca Río Grande - áreas Protegidas Departamentales, Bolivia

Información geoespacial relevante de Áreas Protegidas a nivel Departamental en la Cuenca del Plan Director del Río Grande, presenta 3 categorías: Parque Regional, Área Natural de Manejo Integrado y Monumento Natural. Dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016.

## Ficha técnica

- **Capa original:** `geonode:criogrande_aps_departamental_1f0dab2a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criogrande_aps_departamental_1f0dab2a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_aps_departamental_1f0dab2a)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.448407, -19.402967, -63.084526, -17.866646]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_aps_departamental_1f0dab2a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criogrande_aps_departamental_1f0dab2a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_aps_departamental_1f0dab2a`).
[^metadata]: Metadatos de geonode:criogrande_aps_departamental_1f0dab2a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_aps_departamental_1f0dab2a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_aps_departamental_1f0dab2a/datapackage.json`).
