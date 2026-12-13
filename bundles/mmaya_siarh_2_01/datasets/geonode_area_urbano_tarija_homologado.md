---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Área Urbana Tarija"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información del area urbana Tarija del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_urbano_tarija_homologado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_urbano_tarija_homologado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urbano_tarija_homologado/metadata.json"
    title: "Metadatos de geonode:area_urbano_tarija_homologado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urbano_tarija_homologado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Área Urbana Tarija"
    alt_label:
      - "geonode:area_urbano_tarija_homologado"
      - "geodatosbolivia_mmaya_siarh_2_geonode_area_urbano_tarija_homologado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_urbano_tarija_homologado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6262
      sha256: "ea4c00611c15b03bef61159e719a7a1ca0718e98b848bb25261aaa88e447d6cb"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_urbano_tarija_homologado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7489
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_urbano_tarija_homologado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22743
      sha256: "2f35f4d9d6b6c1c617fbed829c1df41f8726dfe087f109a71699b92e37a75155"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urbano_tarija_homologado/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urbano_tarija_homologado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urbano_tarija_homologado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.787076, -21.600194, -64.652647, -21.465434]
---

# Plan Director Cuenca Río Guadalquivir - Área Urbana Tarija

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información del area urbana Tarija del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:area_urbano_tarija_homologado`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_area_urbano_tarija_homologado`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_urbano_tarija_homologado)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.787076, -21.600194, -64.652647, -21.465434]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urbano_tarija_homologado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_urbano_tarija_homologado) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_urbano_tarija_homologado`).
[^metadata]: Metadatos de geonode:area_urbano_tarija_homologado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urbano_tarija_homologado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urbano_tarija_homologado/datapackage.json`).
