---
type: "Dataset"
title: "Proyectos MIC - Pre Inversión"
description: "Muestra la distribución de los proyectos MIC (pre-inversión) a nivel nacional encarada por el Plan Nacional de Cuencas."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pnc_pre_inversion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pnc_pre_inversion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_pre_inversion/metadata.json"
    title: "Metadatos de geonode:pnc_pre_inversion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_pre_inversion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos MIC - Pre Inversión"
    alt_label:
      - "geonode:pnc_pre_inversion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pnc_pre_inversion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pnc_pre_inversion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1694134
      sha256: "a89a7bde540fd0e6ab4c25c66b37e65fb5058cdcc22cebf6a6f33175f8abc281"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pnc_pre_inversion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3735854
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pnc_pre_inversion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81933
      sha256: "3abdc5ff86fae97e3119734f0232d3475bd75f3a5593baa35dcf758bb2cde84c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_pre_inversion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_pre_inversion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_pre_inversion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.207136, -21.272234, -63.418764, -10.76544]
---

# Proyectos MIC - Pre Inversión

Muestra la distribución de los proyectos MIC (pre-inversión) a nivel nacional encarada por el Plan Nacional de Cuencas.

## Ficha técnica

- **Capa original:** `geonode:pnc_pre_inversion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pnc_pre_inversion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pnc_pre_inversion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 70
- **Extensión WGS84:** `[-69.207136, -21.272234, -63.418764, -10.76544]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_pre_inversion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pnc_pre_inversion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pnc_pre_inversion`).
[^metadata]: Metadatos de geonode:pnc_pre_inversion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_pre_inversion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pnc_pre_inversion/datapackage.json`).
