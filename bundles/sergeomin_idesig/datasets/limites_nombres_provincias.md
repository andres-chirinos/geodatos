---
type: "Dataset"
title: "nombres_provincias"
description: "Capa vectorial limites:nombres_provincias de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_nombres_provincias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_limites_nombres_provincias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_provincias/metadata.json"
    title: "Metadatos de limites:nombres_provincias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_provincias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "nombres_provincias"
    alt_label:
      - "limites:nombres_provincias"
      - "geodatosbolivia_sergeomin_idesig_limites_nombres_provincias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_limites_nombres_provincias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8110
      sha256: "b63f3c5f793965b95d68dd43199670f7479bb467762ff1331cee087d55491f76"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_limites_nombres_provincias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21459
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_provincias/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_provincias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_provincias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.375532, -22.337945, -58.364977, -10.261365]
---

# nombres_provincias

Capa vectorial limites:nombres_provincias de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `limites:nombres_provincias`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_limites_nombres_provincias`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_nombres_provincias)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 118
- **Extensión WGS84:** `[-69.375532, -22.337945, -58.364977, -10.261365]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_provincias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_limites_nombres_provincias) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_nombres_provincias`).
[^metadata]: Metadatos de limites:nombres_provincias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_provincias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_provincias/datapackage.json`).
