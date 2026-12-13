---
type: "Dataset"
title: "Localización de presas en macrocuencas de Bolivia 2010"
description: "El mapa muestra la distribución y ubicación de presas, barreras fabricadas de piedra u hormigón destinados a embalsar el agua de los principales cauces de macrocuencas del territorio boliviano, cuya importancia es decisiva en la agricultura bajo riego, servicios de agua potable, generación de energ…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_presas2010"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_presas2010)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_presas2010/metadata.json"
    title: "Metadatos de geonode:presas2010 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_presas2010/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de presas en macrocuencas de Bolivia 2010"
    alt_label:
      - "geonode:presas2010"
      - "geodatosbolivia_presidencia_geobolivia_geonode_presas2010"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_presas2010/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29915
      sha256: "687b8e242cee7777a96f4cbbd075faaf8aafa28bb33b888d0e4a5fffad98c5a5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_presas2010/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 149022
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_presas2010/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32323
      sha256: "2e3401882c328e5c95d86a8242d2872924668ac179d4994027054cb5d929aed7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_presas2010/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_presas2010/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_presas2010/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.7672, -21.898611, -60.6642, -16.1322]
---

# Localización de presas en macrocuencas de Bolivia 2010

El mapa muestra la distribución y ubicación de presas, barreras fabricadas de piedra u hormigón destinados a embalsar el agua de los principales cauces de macrocuencas del territorio boliviano, cuya importancia es decisiva en la agricultura bajo riego, servicios de agua potable, generación de energía hidroeléctrica, etc. Elaborado por el Viceministerio de recursos hídricos y riego (ARHR) y el Programa de Desarrollo Agropecuario Sustentable (PROAGRO) en el año 2010 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:presas2010`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_presas2010`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_presas2010)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 287
- **Extensión WGS84:** `[-68.7672, -21.898611, -60.6642, -16.1322]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_presas2010/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_presas2010) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_presas2010`).
[^metadata]: Metadatos de geonode:presas2010 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_presas2010/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_presas2010/datapackage.json`).
