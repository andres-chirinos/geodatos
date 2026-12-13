---
type: "Dataset"
title: "limite_provincial"
description: "Capa vectorial limites:limite_provincial de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_limite_provincial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_limites_limite_provincial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_limite_provincial/metadata.json"
    title: "Metadatos de limites:limite_provincial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_limite_provincial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "limite_provincial"
    alt_label:
      - "limites:limite_provincial"
      - "geodatosbolivia_sergeomin_idesig_limites_limite_provincial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_limites_limite_provincial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3961104
      sha256: "b185debb6479c90ff835e6e201bfc0acc30adb5183170113f33b5a5d61bb5c00"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_limites_limite_provincial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8814756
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_limite_provincial/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_limite_provincial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_limite_provincial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468306, -22.346337, -57.636516, -9.901816]
---

# limite_provincial

Capa vectorial limites:limite_provincial de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `limites:limite_provincial`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_limites_limite_provincial`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_limite_provincial)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.468306, -22.346337, -57.636516, -9.901816]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_limite_provincial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_limites_limite_provincial) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_limites_limite_provincial`).
[^metadata]: Metadatos de limites:limite_provincial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_limite_provincial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/limites_limite_provincial/datapackage.json`).
