---
type: "Dataset"
title: "Puentes de la Red Vial Fundamental de Bolivia_ 2020"
description: "El mapa presenta información sobre la localización de puentes que forman parte de la red vial fundamental del país, de tipo punto ubicado en la mitad del puente, aproximadamente son 776 puentes, la longitud esta en metros, se menciona el nombre del puente. Los puentes son construcciones que permite…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc/metadata.json"
    title: "Metadatos de geonode:puente_rvf_abc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes de la Red Vial Fundamental de Bolivia_ 2020"
    alt_label:
      - "geonode:puente_rvf_abc"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 55433
      sha256: "3c3462f56028805ea55d69cbaf416d8317fb5c800d150f04e3c2e06ee281fbcf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 209222
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33764
      sha256: "047cfa43984cefffa88625d38261544a72c1984c636f5c09351623728c7385ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321227, -22.717821, -58.431125, -10.962107]
---

# Puentes de la Red Vial Fundamental de Bolivia_ 2020

El mapa presenta información sobre la localización de puentes que forman parte de la red vial fundamental del país, de tipo punto ubicado en la mitad del puente, aproximadamente son 776 puentes, la longitud esta en metros, se menciona el nombre del puente. Los puentes son construcciones que permiten salvar los accidentes geográficos para una mejor estructuración del territorio nacional. Información administrada por la Administradora Boliviana de Carreteras (ABC), elaborada por la Gerencia Nacional Tecnica, actualizado hasta diciembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:puente_rvf_abc`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 776
- **Extensión WGS84:** `[-69.321227, -22.717821, -58.431125, -10.962107]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puente_rvf_abc`).
[^metadata]: Metadatos de geonode:puente_rvf_abc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puente_rvf_abc/datapackage.json`).
