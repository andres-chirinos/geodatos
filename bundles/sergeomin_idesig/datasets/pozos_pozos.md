---
type: "Dataset"
title: "Pozos"
description: "Capa vectorial pozos:Pozos de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_pozos_pozos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_pozos_pozos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/pozos_pozos/metadata.json"
    title: "Metadatos de pozos:Pozos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/pozos_pozos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos"
    alt_label:
      - "pozos:Pozos"
      - "geodatosbolivia_sergeomin_idesig_pozos_pozos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_pozos_pozos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 425220
      sha256: "b684f6a0f80e332ab3fcc62c37e38c18eb05e9cbe2611fbcc988948f628843b4"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_pozos_pozos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5529855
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/pozos_pozos/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/pozos_pozos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/pozos_pozos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.504632, -22.855467, -58.168932, -10.799864]
---

# Pozos

Capa vectorial pozos:Pozos de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pozos:Pozos`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_pozos_pozos`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_pozos_pozos)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5530
- **Extensión WGS84:** `[-69.504632, -22.855467, -58.168932, -10.799864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/pozos_pozos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_pozos_pozos) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_pozos_pozos`).
[^metadata]: Metadatos de pozos:Pozos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/pozos_pozos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/pozos_pozos/datapackage.json`).
