---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Área Protegida"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información del área protegida del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_protegida)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida/metadata.json"
    title: "Metadatos de geonode:area_protegida en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Área Protegida"
    alt_label:
      - "geonode:area_protegida"
      - "geodatosbolivia_mmaya_siarh_2_geonode_area_protegida"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4197
      sha256: "de28763b08399c5d959b25adebbf1c0c26f5b4729a1129961868e1422e629c75"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 920
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19070
      sha256: "b0c4c468530c26f087e07b9d959c294993771c9364063bbc7f0d3853b56de793"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.12776, -21.855463, -64.808412, -21.289062]
---

# Plan Director Cuenca Río Guadalquivir - Área Protegida

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información del área protegida del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:area_protegida`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_area_protegida`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.12776, -21.855463, -64.808412, -21.289062]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_protegida) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida`).
[^metadata]: Metadatos de geonode:area_protegida en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida/datapackage.json`).
