---
type: "Dataset"
title: "BALANCE HIDRICO 1980 - 2020"
description: "Resultado del Balance Hídrico de Bolivia realizado por el Instituto Ambiental de Estocolmo (SEI), la estimación del balance hídrico es esencial para comprender y gestionar de manera integral los recursos hídricos. Para ello, se analizan y caracterizan variables hidrometeorológicas provenientes de l…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_balance_hidrico_1980_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_balance_hidrico_1980_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_balance_hidrico_1980_2020/metadata.json"
    title: "Metadatos de geonode:balance_hidrico_1980_2020_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_balance_hidrico_1980_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BALANCE HIDRICO 1980 - 2020"
    alt_label:
      - "geonode:balance_hidrico_1980_2020_"
      - "geodatosbolivia_presidencia_geobolivia_geonode_balance_hidrico_1980_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_balance_hidrico_1980_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27615203
      sha256: "8973ada1be4b3356b698e4192455dc36120106d754868b3040378f95fb300f31"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_balance_hidrico_1980_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58439735
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_balance_hidrico_1980_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2343165
      sha256: "383495f1cbd9735c257d6f5b8b00586b4a7d5fb4ead72c8f67e1f8cf5a6ebf2f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_balance_hidrico_1980_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_balance_hidrico_1980_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_balance_hidrico_1980_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# BALANCE HIDRICO 1980 - 2020

Resultado del Balance Hídrico de Bolivia realizado por el Instituto Ambiental de Estocolmo (SEI), la estimación  del balance hídrico es esencial para comprender y gestionar de manera integral los recursos hídricos. Para ello, se analizan y caracterizan variables hidrometeorológicas provenientes de la red de estaciones del SENAMHI Bolivia,  y de otras instituciones meteorológicas de países vecinos, en un contexto espacial y temporal. Para ello, se cuantificaron los flujos de entrada y salida de agua en las diferentes cuencas hidrológicas del país (en concordnacia con las Unidades Hidrograficas de Información), para obtener la variación del volumen de agua en el período 1980 – 2020. Este proceso se realiza mediante la aplicación de modelos hidrológicos gestionado en la herramienta Water Evaluation and Planning System (WEAP).

## Ficha técnica

- **Capa original:** `geonode:balance_hidrico_1980_2020_`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_balance_hidrico_1980_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_balance_hidrico_1980_2020)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_balance_hidrico_1980_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_balance_hidrico_1980_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_balance_hidrico_1980_2020`).
[^metadata]: Metadatos de geonode:balance_hidrico_1980_2020_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_balance_hidrico_1980_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_balance_hidrico_1980_2020/datapackage.json`).
