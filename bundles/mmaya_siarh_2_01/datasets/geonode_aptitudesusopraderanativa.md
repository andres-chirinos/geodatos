---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitudes Uso Pradera Nativa"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de aptitudes uso pradera nativa, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusopraderanativa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusopraderanativa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusopraderanativa/metadata.json"
    title: "Metadatos de geonode:aptitudesusopraderanativa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusopraderanativa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitudes Uso Pradera Nativa"
    alt_label:
      - "geonode:aptitudesusopraderanativa"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusopraderanativa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusopraderanativa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2252399
      sha256: "26106a49f93dd974485b55544d9efc8f94d95ee17494d38547cfa95936796a75"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusopraderanativa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6639198
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusopraderanativa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 959528
      sha256: "addc6b75e87f656f5634d1db2ec027aca6518788da37cfb611926484d30f8858"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusopraderanativa/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusopraderanativa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusopraderanativa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231266, -17.059176, -68.063673, -15.954724]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitudes Uso Pradera Nativa

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de aptitudes uso pradera nativa, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:aptitudesusopraderanativa`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusopraderanativa`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusopraderanativa)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.231266, -17.059176, -68.063673, -15.954724]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusopraderanativa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusopraderanativa) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusopraderanativa`).
[^metadata]: Metadatos de geonode:aptitudesusopraderanativa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusopraderanativa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusopraderanativa/datapackage.json`).
