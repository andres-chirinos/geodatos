---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Microcuencas"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra las microcuencas delimitado y Codificado por el método Pfafstetter para la Identificación de las Cuencas Hidrográficas en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_microcuencas_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_microcuencas_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencas_1/metadata.json"
    title: "Metadatos de geonode:microcuencas_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencas_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Microcuencas"
    alt_label:
      - "geonode:microcuencas_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_microcuencas_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_microcuencas_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 460972
      sha256: "8e3f004d9ed60ebe20add4b0db25543e7465feb1a545941aef3319ce04cf1933"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_microcuencas_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1306995
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_microcuencas_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 237031
      sha256: "4e96ceaa45454c2f32761f874061e19bf0cc295f9c91a96608cc3944626dd000"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencas_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencas_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencas_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370912, -21.375609, -65.415797, -20.295425]
---

# Plan Director Cuenca Río Cotagaita - Microcuencas

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra las microcuencas delimitado y Codificado por el método Pfafstetter para la Identificación de las Cuencas Hidrográficas en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:microcuencas_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_microcuencas_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_microcuencas_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 74
- **Extensión WGS84:** `[-66.370912, -21.375609, -65.415797, -20.295425]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencas_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_microcuencas_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_microcuencas_1`).
[^metadata]: Metadatos de geonode:microcuencas_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencas_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencas_1/datapackage.json`).
