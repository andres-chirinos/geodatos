---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Mancomunidad Chq. Centro"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la informacion demográfica relevante de los municipios que componen la Mancomunidad de Chq Centro. Información provista en el marco del Plan Director de la Cuenca del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_centro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_centro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_centro/metadata.json"
    title: "Metadatos de geonode:mancomunidad_chuquisaca_centro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_centro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Mancomunidad Chq. Centro"
    alt_label:
      - "geonode:mancomunidad_chuquisaca_centro"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_centro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_centro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 203142
      sha256: "1f4270b886363640a2e3d95e589084ec42b105851b4ccd2e967bf758b4d8c709"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_centro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 513101
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_centro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76294
      sha256: "e34ed2a7fac5200c2a28f9322cebee2a02a1ad3d2813120263ff2e113f9d94f6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_centro/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_centro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_centro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.775843, -20.486042, -63.95442, -18.614642]
---

# Plan Director Cuenca Rio Grande - Mancomunidad Chq. Centro

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la informacion demográfica relevante de los municipios que componen la Mancomunidad de Chq Centro. Información provista en el marco del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:mancomunidad_chuquisaca_centro`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_centro`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_centro)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-64.775843, -20.486042, -63.95442, -18.614642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_centro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_centro) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_centro`).
[^metadata]: Metadatos de geonode:mancomunidad_chuquisaca_centro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_centro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_centro/datapackage.json`).
