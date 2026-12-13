---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Predios Proceso de Saneamiento"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la distribución espacial de Predios en proceso de saneamiento dentro de la cuenca del Rio Guadalquivir. Trabajado en base a datos proporcionados por el Instituto Nal. de Reforma Agraria."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_predios_proceso_saneamiento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_predios_proceso_saneamiento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_proceso_saneamiento/metadata.json"
    title: "Metadatos de geonode:predios_proceso_saneamiento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_proceso_saneamiento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Predios Proceso de Saneamiento"
    alt_label:
      - "geonode:predios_proceso_saneamiento"
      - "geodatosbolivia_mmaya_siarh_2_geonode_predios_proceso_saneamiento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_predios_proceso_saneamiento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26117658
      sha256: "9e7f902e1afba3af6240a689b2b576952d4aac9785446c15ea0f1c54e92b795d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_predios_proceso_saneamiento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66927336
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_predios_proceso_saneamiento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4989154
      sha256: "afd9ee674a79a05f0e00d25f28d8ab73010ad3e367e65000a00006e667e9a3a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_proceso_saneamiento/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_proceso_saneamiento/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_proceso_saneamiento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.011384, -22.000809, -64.436018, -21.215318]
---

# Plan Director Cuenca Río Guadalquivir - Predios Proceso de Saneamiento

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la distribución espacial  de Predios en proceso de saneamiento dentro de la cuenca del Rio Guadalquivir. Trabajado en base a datos proporcionados por el Instituto Nal. de Reforma Agraria.

## Ficha técnica

- **Capa original:** `geonode:predios_proceso_saneamiento`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_predios_proceso_saneamiento`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_predios_proceso_saneamiento)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 21087
- **Extensión WGS84:** `[-65.011384, -22.000809, -64.436018, -21.215318]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_proceso_saneamiento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_predios_proceso_saneamiento) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_predios_proceso_saneamiento`).
[^metadata]: Metadatos de geonode:predios_proceso_saneamiento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_proceso_saneamiento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_proceso_saneamiento/datapackage.json`).
