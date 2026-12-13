---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Ríos 1:100.000"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los ríos escala 1:100.000 en el marco del Plan Director de la Cuenca del Rio Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_100000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_100000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_100000/metadata.json"
    title: "Metadatos de geonode:azero_rios_100000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_100000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Ríos 1:100.000"
    alt_label:
      - "geonode:azero_rios_100000"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_100000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_100000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51782
      sha256: "ecf2628dbe0b02bc9814ffe91124108cb737af8ed81a46e4a714cec690b0fc25"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_100000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 146587
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_100000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62468
      sha256: "63e3db584fb893dbe25618300311470b5a8eed6f8cf55990bad9e2807e827f9b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_100000/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_100000/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_100000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.667333, -20.065723, -63.908509, -18.983629]
---

# Plan Director Cuenca Río Azero - Ríos 1:100.000

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los ríos escala 1:100.000 en el marco del Plan Director de la Cuenca del Rio Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_rios_100000`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_100000`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_100000)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 250
- **Extensión WGS84:** `[-64.667333, -20.065723, -63.908509, -18.983629]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_100000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_100000) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_100000`).
[^metadata]: Metadatos de geonode:azero_rios_100000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_100000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_100000/datapackage.json`).
