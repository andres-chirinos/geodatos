---
type: "Dataset"
title: "UH_Nivel_1"
description: "Capa vectorial cuencas_nivel:UH_Nivel_1 de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel_1/metadata.json"
    title: "Metadatos de cuencas_nivel:UH_Nivel_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "UH_Nivel_1"
    alt_label:
      - "cuencas_nivel:UH_Nivel_1"
      - "geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2638210
      sha256: "a54f55a490039d94cef43276be6d2e0adf8ce1a4433ca2622b00e1d35c48a76b"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8347202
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel_1/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# UH_Nivel_1

Capa vectorial cuencas_nivel:UH_Nivel_1 de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cuencas_nivel:UH_Nivel_1`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel_1`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel_1)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel_1) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_cuencas_nivel_uh_nivel_1`).
[^metadata]: Metadatos de cuencas_nivel:UH_Nivel_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cuencas_nivel_uh_nivel_1/datapackage.json`).
