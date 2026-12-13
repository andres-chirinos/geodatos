---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Capitales de Municipios"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de las capitales municipales que comprende la cuenca, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capitales_de_municipios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capitales_de_municipios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_de_municipios/metadata.json"
    title: "Metadatos de geonode:capitales_de_municipios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_de_municipios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Capitales de Municipios"
    alt_label:
      - "geonode:capitales_de_municipios"
      - "geodatosbolivia_mmaya_siarh_2_geonode_capitales_de_municipios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capitales_de_municipios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3531
      sha256: "50e014f38151498226216406a990b3c18acea92815a7bdc0a44c05e4bf5fc6ff"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capitales_de_municipios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5036
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capitales_de_municipios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21428
      sha256: "3bdad79bc35b55dfd93476c5fc0064f04bd106860f1c179e3d212e49732aa861"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_de_municipios/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_de_municipios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_de_municipios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.526923, -18.492669, -63.308601, -17.108944]
---

# Plan Director Cuenca Río Yapacaní - Capitales de Municipios

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de las capitales municipales que comprende la cuenca, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:capitales_de_municipios`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_capitales_de_municipios`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capitales_de_municipios)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-64.526923, -18.492669, -63.308601, -17.108944]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_de_municipios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capitales_de_municipios) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capitales_de_municipios`).
[^metadata]: Metadatos de geonode:capitales_de_municipios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_de_municipios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_de_municipios/datapackage.json`).
