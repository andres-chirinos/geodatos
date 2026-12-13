---
type: "Dataset"
title: "Generacion_Hidroelectrica_2018"
description: "Capa vectorial geonode:Generacion_Hidroelectrica_2018 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_generacion_hidroelectrica_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_generacion_hidroelectrica_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_generacion_hidroelectrica_2018/metadata.json"
    title: "Metadatos de geonode:Generacion_Hidroelectrica_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_generacion_hidroelectrica_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Generacion_Hidroelectrica_2018"
    alt_label:
      - "geonode:Generacion_Hidroelectrica_2018"
      - "geodatosbolivia_mhe_geoportal_geonode_generacion_hidroelectrica_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_generacion_hidroelectrica_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5007
      sha256: "513a65bab580a32cb9add191a270895ae1eb701748c3a4b67af3a758e3c53f8d"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_generacion_hidroelectrica_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12504
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_generacion_hidroelectrica_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21368
      sha256: "3124bd95bdfef80b02f1ff8c346d7eb6ab68afa092bd4324f8ee8956d96461bf"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_generacion_hidroelectrica_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_generacion_hidroelectrica_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_generacion_hidroelectrica_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.140636, -22.226199, -63.522532, -10.161726]
---

# Generacion_Hidroelectrica_2018

Capa vectorial geonode:Generacion_Hidroelectrica_2018 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Generacion_Hidroelectrica_2018`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_generacion_hidroelectrica_2018`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_generacion_hidroelectrica_2018)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 49
- **Extensión WGS84:** `[-68.140636, -22.226199, -63.522532, -10.161726]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_generacion_hidroelectrica_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_generacion_hidroelectrica_2018) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_generacion_hidroelectrica_2018`).
[^metadata]: Metadatos de geonode:Generacion_Hidroelectrica_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_generacion_hidroelectrica_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_generacion_hidroelectrica_2018/datapackage.json`).
