---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Concesiones Mineras (Pertenencias)"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación de lagunas en la Cuenca del Plan Director del Río Grande."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_concesiones_mineras_pertinencia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_concesiones_mineras_pertinencia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesiones_mineras_pertinencia/metadata.json"
    title: "Metadatos de geonode:concesiones_mineras_pertinencia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesiones_mineras_pertinencia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Concesiones Mineras (Pertenencias)"
    alt_label:
      - "geonode:concesiones_mineras_pertinencia"
      - "geodatosbolivia_mmaya_siarh_2_geonode_concesiones_mineras_pertinencia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_concesiones_mineras_pertinencia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 153986
      sha256: "20314dac887f97fc938f3ad2fdabb7dcaaad5dce8cb98d462df3cd80e46a8255"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_concesiones_mineras_pertinencia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 656412
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_concesiones_mineras_pertinencia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 115327
      sha256: "db4c778004f96c759ff84fb3d761c1a3b1bf20a86ace46cae5a48059166b6e7b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesiones_mineras_pertinencia/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesiones_mineras_pertinencia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesiones_mineras_pertinencia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.853897, -19.15987, -63.204894, -17.314273]
---

# Plan Director Cuenca Río Grande - Concesiones Mineras (Pertenencias)

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación de lagunas en la Cuenca del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:concesiones_mineras_pertinencia`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_concesiones_mineras_pertinencia`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_concesiones_mineras_pertinencia)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 746
- **Extensión WGS84:** `[-66.853897, -19.15987, -63.204894, -17.314273]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesiones_mineras_pertinencia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_concesiones_mineras_pertinencia) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_concesiones_mineras_pertinencia`).
[^metadata]: Metadatos de geonode:concesiones_mineras_pertinencia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesiones_mineras_pertinencia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_concesiones_mineras_pertinencia/datapackage.json`).
