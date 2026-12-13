---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Socioeconómia de los Municipios"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la información relevante de la Socioeconómia de los municipios que contempla la cuenca, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_municipios_socioeconomico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_municipios_socioeconomico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_socioeconomico/metadata.json"
    title: "Metadatos de geonode:municipios_socioeconomico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_socioeconomico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Socioeconómia de los Municipios"
    alt_label:
      - "geonode:municipios_socioeconomico"
      - "geodatosbolivia_mmaya_siarh_2_geonode_municipios_socioeconomico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_municipios_socioeconomico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 381302
      sha256: "bc4b2fc2ed4b6b83ed8295c2ba99f923428e6e3ba6d9b0c6f1461e4de7162fb4"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_municipios_socioeconomico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1068402
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_municipios_socioeconomico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 137636
      sha256: "ab8558aadadc049b52b341cee08b92fa3301e21e786379387bf7e31d20a2f560"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_socioeconomico/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_socioeconomico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_socioeconomico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.354141, -20.961256, -65.894582, -17.026986]
---

# Plan Director Cuenca Lago Poopó - Socioeconómia de los Municipios

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la información relevante de la Socioeconómia de los municipios que contempla la cuenca, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:municipios_socioeconomico`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_municipios_socioeconomico`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_municipios_socioeconomico)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.354141, -20.961256, -65.894582, -17.026986]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_socioeconomico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_municipios_socioeconomico) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_municipios_socioeconomico`).
[^metadata]: Metadatos de geonode:municipios_socioeconomico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_socioeconomico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_socioeconomico/datapackage.json`).
