---
type: "Dataset"
title: "Tiempo_de_concentracion_por_subcuenca"
description: "Capa vectorial serv-ecos:Tiempo_de_concentracion_por_subcuenca de RAISG - AMA archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "raisg_ama"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_serv_ecos_tiempo_de_concentracion_por_subcuenca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_serv_ecos_tiempo_de_concentracion_por_subcuenca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_tiempo_de_concentracion_por_subcuenca/metadata.json"
    title: "Metadatos de serv-ecos:Tiempo_de_concentracion_por_subcuenca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_tiempo_de_concentracion_por_subcuenca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tiempo_de_concentracion_por_subcuenca"
    alt_label:
      - "serv-ecos:Tiempo_de_concentracion_por_subcuenca"
      - "geodatosbolivia_raisg_ama_serv_ecos_tiempo_de_concentracion_por_subcuenca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_serv_ecos_tiempo_de_concentracion_por_subcuenca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13754011
      sha256: "8d585d0818fe6eded74eceacf05d261fc1ddb795e04a2aad56c988184c0e4f3d"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_serv_ecos_tiempo_de_concentracion_por_subcuenca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57290932
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_serv_ecos_tiempo_de_concentracion_por_subcuenca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6224718
      sha256: "4ddbbd9a573d1c1affab9a79b3209304783307efabc5bed56d2a630d2b075691"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/raisg_ama.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_tiempo_de_concentracion_por_subcuenca/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_tiempo_de_concentracion_por_subcuenca/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_tiempo_de_concentracion_por_subcuenca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.613956, -20.53515, -43.595191, 10.059151]
---

# Tiempo_de_concentracion_por_subcuenca

Capa vectorial serv-ecos:Tiempo_de_concentracion_por_subcuenca de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `serv-ecos:Tiempo_de_concentracion_por_subcuenca`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_serv_ecos_tiempo_de_concentracion_por_subcuenca`](https://archive.org/details/geodatosbolivia_raisg_ama_serv_ecos_tiempo_de_concentracion_por_subcuenca)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 11193
- **Extensión WGS84:** `[-79.613956, -20.53515, -43.595191, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_tiempo_de_concentracion_por_subcuenca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_serv_ecos_tiempo_de_concentracion_por_subcuenca) (`https://archive.org/details/geodatosbolivia_raisg_ama_serv_ecos_tiempo_de_concentracion_por_subcuenca`).
[^metadata]: Metadatos de serv-ecos:Tiempo_de_concentracion_por_subcuenca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_tiempo_de_concentracion_por_subcuenca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_tiempo_de_concentracion_por_subcuenca/datapackage.json`).
