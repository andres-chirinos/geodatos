---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Estaciones de Precipitación"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información relevante de las estaciones de precipitacion, ubicadas en el área del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_precipitacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones_precipitacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_precipitacion/metadata.json"
    title: "Metadatos de geonode:estaciones_precipitacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_precipitacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Estaciones de Precipitación"
    alt_label:
      - "geonode:estaciones_precipitacion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_estaciones_precipitacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_precipitacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5453
      sha256: "fb02cd4d934652bf69627f14ba4bd94a6196d408824366a0d336c761661600bd"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_precipitacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7247
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_precipitacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20688
      sha256: "44da4435f7e312e522cbb3dbdbd0cbb6aef9c90fab6bd30af3c10e486c759e8b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_precipitacion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_precipitacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_precipitacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.878333, -21.902222, -64.550833, -21.308056]
---

# Plan Director Cuenca Río Guadalquivir - Estaciones de Precipitación

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información relevante de las estaciones de precipitacion, ubicadas en el área del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:estaciones_precipitacion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_estaciones_precipitacion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_precipitacion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-64.878333, -21.902222, -64.550833, -21.308056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_precipitacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones_precipitacion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_precipitacion`).
[^metadata]: Metadatos de geonode:estaciones_precipitacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_precipitacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_precipitacion/datapackage.json`).
