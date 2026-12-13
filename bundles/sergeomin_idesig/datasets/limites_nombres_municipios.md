---
type: "Dataset"
title: "nombres_municipios"
description: "Capa vectorial limites:nombres_municipios de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_nombres_municipios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_limites_nombres_municipios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_municipios/metadata.json"
    title: "Metadatos de limites:nombres_municipios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_municipios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "nombres_municipios"
    alt_label:
      - "limites:nombres_municipios"
      - "geodatosbolivia_sergeomin_idesig_limites_nombres_municipios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_limites_nombres_municipios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19463
      sha256: "5af2233476dcdb4a4fdf5f27df44e9a6914531d270e8dc9e2d08b38b7d74e7cc"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_limites_nombres_municipios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 61808
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/sergeomin_idesig.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_municipios/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_municipios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_municipios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.519416, -22.723189, -57.710401, -10.078093]
---

# nombres_municipios

Capa vectorial limites:nombres_municipios de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `limites:nombres_municipios`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_limites_nombres_municipios`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_nombres_municipios)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.519416, -22.723189, -57.710401, -10.078093]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_municipios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_limites_nombres_municipios) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_nombres_municipios`).
[^metadata]: Metadatos de limites:nombres_municipios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_municipios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_municipios/datapackage.json`).
