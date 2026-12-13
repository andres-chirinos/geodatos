---
type: "Dataset"
title: "Pozos VIDECI COFADENA"
description: "Ubicación de pozos realizados por COFADENA"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_videci_cofadena"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozos_videci_cofadena)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_videci_cofadena/metadata.json"
    title: "Metadatos de geonode:pozos_videci_cofadena en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_videci_cofadena/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos VIDECI COFADENA"
    alt_label:
      - "geonode:pozos_videci_cofadena"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pozos_videci_cofadena"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_videci_cofadena/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3025
      sha256: "5bddf1cbb3f108315accdb6efdf19b49d896e5baffa714acf8a87fd5b11e9e1c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_videci_cofadena/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2146
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_videci_cofadena/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18863
      sha256: "173dba674377f0bdc9cc32cf21c19cf7dc7560fa9e3eb6b199c22d7192e74e40"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_videci_cofadena/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_videci_cofadena/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_videci_cofadena/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-60.791083, -17.964173, -60.288218, -17.426377]
---

# Pozos VIDECI COFADENA

Ubicación de pozos realizados por COFADENA

## Ficha técnica

- **Capa original:** `geonode:pozos_videci_cofadena`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pozos_videci_cofadena`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_videci_cofadena)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-60.791083, -17.964173, -60.288218, -17.426377]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_videci_cofadena/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozos_videci_cofadena) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_videci_cofadena`).
[^metadata]: Metadatos de geonode:pozos_videci_cofadena en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_videci_cofadena/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_videci_cofadena/datapackage.json`).
