---
type: "Dataset"
title: "nombres_departamentos"
description: "Capa vectorial limites:nombres_departamentos de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_nombres_departamentos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_limites_nombres_departamentos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_departamentos/metadata.json"
    title: "Metadatos de limites:nombres_departamentos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_departamentos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "nombres_departamentos"
    alt_label:
      - "limites:nombres_departamentos"
      - "geodatosbolivia_sergeomin_idesig_limites_nombres_departamentos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_limites_nombres_departamentos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2345
      sha256: "728521e343ce18974ae1d8decaf9e788c94447862050db75e5c75e649c99974d"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_limites_nombres_departamentos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2744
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_departamentos/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_departamentos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_departamentos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.175937, -21.883753, -61.561157, -11.08531]
---

# nombres_departamentos

Capa vectorial limites:nombres_departamentos de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `limites:nombres_departamentos`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_limites_nombres_departamentos`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_nombres_departamentos)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.175937, -21.883753, -61.561157, -11.08531]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_departamentos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_limites_nombres_departamentos) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_nombres_departamentos`).
[^metadata]: Metadatos de limites:nombres_departamentos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_departamentos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_nombres_departamentos/datapackage.json`).
