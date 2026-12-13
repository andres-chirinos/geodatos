---
type: "Dataset"
title: "Plan Director Cuenca Río Pilcomayo - Presas_ Bolivia"
description: "El mapa muestra la localización de 96 presas en la Cuenca del Río Pilcomayo ubicado en los departamentos: Oruro, Potosí, Chuquisaca y Tarija, los usos son: Agua Potable, Minería y Riego, la presa es una estructura que se emplaza en una corriente de agua para embalsarla y/o desviarla para su posteri…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_presas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_presas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_presas/metadata.json"
    title: "Metadatos de geonode:cpilcomayo_presas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_presas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pilcomayo - Presas_ Bolivia"
    alt_label:
      - "geonode:cpilcomayo_presas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_presas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_presas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13419
      sha256: "d739d19ad0fc09b0eb81164241bb1bca58e2efbf36d58d9346c6dbbd6c7c8aa0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_presas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46771
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_presas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23347
      sha256: "57dd170d75aafb5a48f6fb427318b8afb315d16d06284d52fec075fbff2d72e7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_presas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_presas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_presas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.9961, -21.233889, -63.4, -19.1792]
---

# Plan Director Cuenca Río Pilcomayo - Presas_ Bolivia

El mapa muestra la localización de 96 presas en la Cuenca del Río Pilcomayo ubicado en los departamentos: Oruro, Potosí, Chuquisaca y Tarija, los usos son: Agua Potable, Minería y Riego, la presa es una estructura que se emplaza en una corriente de agua para embalsarla y/o desviarla para su posterior aprovechamiento o para proteger una zona de sus efectos dañinos. Dato obtenido del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016, a escala 1:250.000

## Ficha técnica

- **Capa original:** `geonode:cpilcomayo_presas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_presas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_presas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 96
- **Extensión WGS84:** `[-65.9961, -21.233889, -63.4, -19.1792]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_presas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_presas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_presas`).
[^metadata]: Metadatos de geonode:cpilcomayo_presas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_presas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_presas/datapackage.json`).
