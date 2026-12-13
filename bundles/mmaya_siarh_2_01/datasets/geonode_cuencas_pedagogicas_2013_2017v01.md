---
type: "Dataset"
title: "Cuencas Pedagógicas 2013 - 2017 (PNC II)"
description: "Proyectos de Cuencas Pedagógicas entre las gestiones 2013 - 2017, en el marco del Plan Nacional de Cuencas (PNC)"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_pedagogicas_2013_2017v01"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuencas_pedagogicas_2013_2017v01)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_pedagogicas_2013_2017v01/metadata.json"
    title: "Metadatos de geonode:cuencas_pedagogicas_2013_2017v01 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_pedagogicas_2013_2017v01/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas Pedagógicas 2013 - 2017 (PNC II)"
    alt_label:
      - "geonode:cuencas_pedagogicas_2013_2017v01"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuencas_pedagogicas_2013_2017v01"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_pedagogicas_2013_2017v01/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 73667
      sha256: "303a3f7deeed13f7e84e78c721168ab886f6668d337dc91f70ffc4d6e955c353"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_pedagogicas_2013_2017v01/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 185396
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_pedagogicas_2013_2017v01/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28948
      sha256: "433aaf2865470bf2329d91f020a5726bbc59b5251c2069c55860b7bbc80a7dd9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_pedagogicas_2013_2017v01/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_pedagogicas_2013_2017v01/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_pedagogicas_2013_2017v01/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.872251, -19.583345, -64.333453, -16.453667]
---

# Cuencas Pedagógicas 2013 - 2017 (PNC II)

Proyectos de Cuencas Pedagógicas entre las gestiones 2013 - 2017, en el marco del Plan Nacional de Cuencas (PNC)

## Ficha técnica

- **Capa original:** `geonode:cuencas_pedagogicas_2013_2017v01`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuencas_pedagogicas_2013_2017v01`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_pedagogicas_2013_2017v01)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.872251, -19.583345, -64.333453, -16.453667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_pedagogicas_2013_2017v01/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuencas_pedagogicas_2013_2017v01) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_pedagogicas_2013_2017v01`).
[^metadata]: Metadatos de geonode:cuencas_pedagogicas_2013_2017v01 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_pedagogicas_2013_2017v01/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_pedagogicas_2013_2017v01/datapackage.json`).
