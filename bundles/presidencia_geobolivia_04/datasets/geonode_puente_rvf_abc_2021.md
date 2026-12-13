---
type: "Dataset"
title: "Puentes de la Red Vial Fundamental de Bolivia_ 2021"
description: "El mapa presenta información sobre la localización de puentes que forman parte de la red vial fundamental del país (de tipo linea), aproximadamente son 776 puentes, la longitud esta en metros, se menciona el nombre del puente, la coordenadas geográficas latitud y longitud. Los puentes son construcc…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc_2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc_2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc_2021/metadata.json"
    title: "Metadatos de geonode:puente_rvf_abc_2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc_2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes de la Red Vial Fundamental de Bolivia_ 2021"
    alt_label:
      - "geonode:puente_rvf_abc_2021"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc_2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc_2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 81195
      sha256: "1a496fbf459e5f7ab4b8499da129b9a23a1b3b86a019a8cb9a370dddb8e65029"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc_2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 292488
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc_2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30028
      sha256: "5fe34904cb7de5f499ba1e393f87ca770db67a8f05a94d42b18a79883ffa6003"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc_2021/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc_2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc_2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321308, -22.717877, -58.431045, -10.962055]
---

# Puentes de la Red Vial Fundamental de Bolivia_ 2021

El mapa presenta información sobre la localización de puentes que forman parte de la red vial fundamental del país (de tipo linea), aproximadamente son 776 puentes, la longitud esta en metros, se menciona el nombre del puente, la coordenadas geográficas latitud y longitud. Los puentes son construcciones que permiten salvar los accidentes geográficos para una mejor estructuración del territorio nacional. Información administrada por la Administradora Boliviana de Carreteras (ABC), elaborada por la Gerencia Nacional Técnica, dato de la gestión 2021.

## Ficha técnica

- **Capa original:** `geonode:puente_rvf_abc_2021`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc_2021`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc_2021)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 776
- **Extensión WGS84:** `[-69.321308, -22.717877, -58.431045, -10.962055]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc_2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc_2021) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc_2021`).
[^metadata]: Metadatos de geonode:puente_rvf_abc_2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc_2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc_2021/datapackage.json`).
