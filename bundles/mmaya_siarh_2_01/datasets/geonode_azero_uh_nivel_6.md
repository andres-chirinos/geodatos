---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - UH Nivel 6"
description: "PDCRA (Plan Director de la Cuenca Rio Azero). Muestra la georreferenciación y la información relevante de las unidades hidrográficas nivel 6, en el marco del Plan Director de la Cuenca del Rio Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_6/metadata.json"
    title: "Metadatos de geonode:azero_uh_nivel_6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - UH Nivel 6"
    alt_label:
      - "geonode:azero_uh_nivel_6"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 208504
      sha256: "b20e0d86fa9de1676acbfeae8576b35399302e02bb8d86afba67d35deb2cde96"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 532384
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70408
      sha256: "627ef2ede3fa4adfeeac718bdddc1377c0eed88c724ed566d4a29d2ffeafae64"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_6/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.691553, -20.100523, -63.90022, -18.977193]
---

# Plan Director Cuenca Río Azero - UH Nivel 6

PDCRA (Plan Director de la Cuenca Rio Azero). Muestra la georreferenciación y la información relevante de las unidades hidrográficas nivel 6, en el marco del Plan Director de la Cuenca del Rio Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_uh_nivel_6`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_6`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_6)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-64.691553, -20.100523, -63.90022, -18.977193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_6) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_6`).
[^metadata]: Metadatos de geonode:azero_uh_nivel_6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_6/datapackage.json`).
