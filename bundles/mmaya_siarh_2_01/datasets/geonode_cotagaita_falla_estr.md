---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Fallas y Alineamientos"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la estructura y la información relevante falla y alineamientos (Anticlinal, Dique, Falla, Sinclinal y Rumbo) en el marco del Plan Director de la Cuenca del Rio Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_falla_estr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_falla_estr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_falla_estr/metadata.json"
    title: "Metadatos de geonode:cotagaita_falla_estr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_falla_estr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Fallas y Alineamientos"
    alt_label:
      - "geonode:cotagaita_falla_estr"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_falla_estr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_falla_estr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 131189
      sha256: "97442237bba4b16952170675c320f36847e715c31e5e7e9d7d482742a356d5bb"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_falla_estr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 357061
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_falla_estr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 134929
      sha256: "5f84e6f55191eb034b077fc82a154bb8261bdb7a5d7239ce56b72613d5ed063b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_falla_estr/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_falla_estr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_falla_estr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.359701, -21.36567, -65.417432, -20.297761]
---

# Plan Director Cuenca Río Cotagaita – Fallas y Alineamientos

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la estructura y la información relevante falla y alineamientos  (Anticlinal, Dique, Falla, Sinclinal  y Rumbo) en el marco del Plan Director de la Cuenca del Rio Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:cotagaita_falla_estr`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_falla_estr`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_falla_estr)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 639
- **Extensión WGS84:** `[-66.359701, -21.36567, -65.417432, -20.297761]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_falla_estr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_falla_estr) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_falla_estr`).
[^metadata]: Metadatos de geonode:cotagaita_falla_estr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_falla_estr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_falla_estr/datapackage.json`).
