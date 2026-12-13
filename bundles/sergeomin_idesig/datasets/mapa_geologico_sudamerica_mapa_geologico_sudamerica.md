---
type: "Dataset"
title: "mapa_geologico_sudamerica"
description: "Capa vectorial mapa_geologico_sudamerica:mapa_geologico_sudamerica de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_mapa_geologico_sudamerica_mapa_geologico_sudamerica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_mapa_geologico_sudamerica_mapa_geologico_sudamerica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/mapa_geologico_sudamerica_mapa_geologico_sudamerica/metadata.json"
    title: "Metadatos de mapa_geologico_sudamerica:mapa_geologico_sudamerica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/mapa_geologico_sudamerica_mapa_geologico_sudamerica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mapa_geologico_sudamerica"
    alt_label:
      - "mapa_geologico_sudamerica:mapa_geologico_sudamerica"
      - "geodatosbolivia_sergeomin_idesig_mapa_geologico_sudamerica_mapa_geologico_sudamerica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_mapa_geologico_sudamerica_mapa_geologico_sudamerica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6868001
      sha256: "2447833d45f91f4e72e710b2be00988c3779611824c84b562f88704e89179518"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_mapa_geologico_sudamerica_mapa_geologico_sudamerica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24454012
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/mapa_geologico_sudamerica_mapa_geologico_sudamerica/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/mapa_geologico_sudamerica_mapa_geologico_sudamerica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/mapa_geologico_sudamerica_mapa_geologico_sudamerica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-91.660691, -55.981981, -34.793379, 13.397559]
---

# mapa_geologico_sudamerica

Capa vectorial mapa_geologico_sudamerica:mapa_geologico_sudamerica de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapa_geologico_sudamerica:mapa_geologico_sudamerica`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_mapa_geologico_sudamerica_mapa_geologico_sudamerica`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_mapa_geologico_sudamerica_mapa_geologico_sudamerica)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8597
- **Extensión WGS84:** `[-91.660691, -55.981981, -34.793379, 13.397559]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/mapa_geologico_sudamerica_mapa_geologico_sudamerica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_mapa_geologico_sudamerica_mapa_geologico_sudamerica) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_mapa_geologico_sudamerica_mapa_geologico_sudamerica`).
[^metadata]: Metadatos de mapa_geologico_sudamerica:mapa_geologico_sudamerica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/mapa_geologico_sudamerica_mapa_geologico_sudamerica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/mapa_geologico_sudamerica_mapa_geologico_sudamerica/datapackage.json`).
