---
type: "Dataset"
title: "Plan Director Cuenca Río Azero -Ríos 1:50.000"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los ríos escala 1:50.000 en el marco del Plan Director de la Cuenca del Rio Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000_1/metadata.json"
    title: "Metadatos de geonode:azero_rios_50000_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero -Ríos 1:50.000"
    alt_label:
      - "geonode:azero_rios_50000_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 110674
      sha256: "3e4a3097bc07125e704397b022bd38d6e6ea3d669a2a4acf965684e88a06df5a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 353978
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 79551
      sha256: "5caf1847377de36db3f471632b34dfdff6f4c41be41f0f65542e11d53bb38056"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.657075, -20.0922, -63.910365, -18.97864]
---

# Plan Director Cuenca Río Azero -Ríos 1:50.000

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los ríos escala 1:50.000 en el marco del Plan Director de la Cuenca del Rio Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_rios_50000_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 655
- **Extensión WGS84:** `[-64.657075, -20.0922, -63.910365, -18.97864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000_1`).
[^metadata]: Metadatos de geonode:azero_rios_50000_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000_1/datapackage.json`).
