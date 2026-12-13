---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Límite Municipales"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información sobre superficies de los municipios del Plan Director de la Cuenca del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_municipios_cuenca_rio_grande_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_municipios_cuenca_rio_grande_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_cuenca_rio_grande_1/metadata.json"
    title: "Metadatos de geonode:municipios_cuenca_rio_grande_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_cuenca_rio_grande_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Límite Municipales"
    alt_label:
      - "geonode:municipios_cuenca_rio_grande_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_municipios_cuenca_rio_grande_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_municipios_cuenca_rio_grande_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2371307
      sha256: "636748d0bb77f9bacf0ed46edf8c1fd1b15bfa3dfb5ddfb7de9464915f3d518f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_municipios_cuenca_rio_grande_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7594552
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_municipios_cuenca_rio_grande_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 521929
      sha256: "af11f1011ac0d88830fccad4e59f659aa47bad88f125bd861bff73eefc1f5170"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_cuenca_rio_grande_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_cuenca_rio_grande_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_cuenca_rio_grande_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.004171, -21.003698, -61.129275, -15.802045]
---

# Plan Director Cuenca Rio Grande - Límite Municipales

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información sobre superficies de los municipios del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:municipios_cuenca_rio_grande_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_municipios_cuenca_rio_grande_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_municipios_cuenca_rio_grande_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 108
- **Extensión WGS84:** `[-67.004171, -21.003698, -61.129275, -15.802045]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_cuenca_rio_grande_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_municipios_cuenca_rio_grande_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_municipios_cuenca_rio_grande_1`).
[^metadata]: Metadatos de geonode:municipios_cuenca_rio_grande_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_cuenca_rio_grande_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_cuenca_rio_grande_1/datapackage.json`).
