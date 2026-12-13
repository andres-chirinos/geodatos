---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Áreas Protegidas Departamentales_ Bolivia"
description: "El mapa muestra información relevante de Áreas Protegidas a nivel Departamental en la Cuenca del Plan Director del Río Grande, presenta 3 categorías: Parque Regional, Área Natural de Manejo Integrado y Monumento Natural. Dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_departamental"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_departamental)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_departamental/metadata.json"
    title: "Metadatos de geonode:criogrande_aps_departamental en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_departamental/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Áreas Protegidas Departamentales_ Bolivia"
    alt_label:
      - "geonode:criogrande_aps_departamental"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_departamental"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_departamental/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 39725
      sha256: "8c2693d492a26801b7000a6e16df7f23935e45f3fc75e4923c6edc9d7a540222"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_departamental/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69368
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_departamental/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43176
      sha256: "fef6962a6366170f0b50ac96865363d68e42f57f16fb5ebd593d577bbc260957"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_departamental/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_departamental/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_departamental/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.448407, -19.402967, -63.084526, -17.866646]
---

# Plan Director de la Cuenca Río Grande - Áreas Protegidas Departamentales_ Bolivia

El mapa muestra información relevante de Áreas Protegidas a nivel Departamental en la Cuenca del Plan Director del Río Grande, presenta 3 categorías: Parque Regional, Área Natural de Manejo Integrado y Monumento Natural. Dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016.

## Ficha técnica

- **Capa original:** `geonode:criogrande_aps_departamental`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_departamental`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_departamental)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.448407, -19.402967, -63.084526, -17.866646]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_departamental/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_departamental) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_aps_departamental`).
[^metadata]: Metadatos de geonode:criogrande_aps_departamental en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_departamental/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_aps_departamental/datapackage.json`).
