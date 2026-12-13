---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Minas"
description: "PDCRG (Plan Director de la Cuenca Río Grande). Cobertura con información georreferenciada de Minas e información geológica y minera ubicadas en el área del Plan Director de la Cuenca del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_minas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_minas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_minas/metadata.json"
    title: "Metadatos de geonode:minas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_minas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Minas"
    alt_label:
      - "geonode:minas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_minas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_minas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10700
      sha256: "1c941e1e1f6beaf967ad9169713e22571c28e9b195d94d864f6040775d49c44f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_minas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42941
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_minas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37437
      sha256: "c50fd6d73e13c1f4e494d7cefafa105b0466f0e38855a5c868f363d40d7214a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_minas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_minas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_minas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.884128, -19.120314, -65.00157, -17.47712]
---

# Plan Director Cuenca Rio Grande - Minas

PDCRG (Plan Director de la Cuenca Río Grande). Cobertura con información georreferenciada de Minas e información geológica y minera ubicadas en el área del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:minas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_minas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_minas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-66.884128, -19.120314, -65.00157, -17.47712]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_minas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_minas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_minas`).
[^metadata]: Metadatos de geonode:minas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_minas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_minas/datapackage.json`).
