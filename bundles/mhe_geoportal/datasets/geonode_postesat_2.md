---
type: "Dataset"
title: "PostesAT_2"
description: "Capa vectorial geonode:PostesAT_2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_postesat_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_postesat_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_postesat_2/metadata.json"
    title: "Metadatos de geonode:PostesAT_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_postesat_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PostesAT_2"
    alt_label:
      - "geonode:PostesAT_2"
      - "geodatosbolivia_mhe_geoportal_geonode_postesat_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_postesat_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11033
      sha256: "7d6c9e6b74e260e7a21f2884d79e58bc011c8c14b6fe180c85bf0c02922044c3"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_postesat_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62061
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_postesat_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29897
      sha256: "085b3a27cd7eb96d7181d6ad411edb7883eae5bb31f145812e9ef15f195156dd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_postesat_2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_postesat_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_postesat_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.277037, -17.650168, -67.12677, -17.382176]
---

# PostesAT_2

Capa vectorial geonode:PostesAT_2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:PostesAT_2`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_postesat_2`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_postesat_2)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 189
- **Extensión WGS84:** `[-67.277037, -17.650168, -67.12677, -17.382176]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_postesat_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_postesat_2) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_postesat_2`).
[^metadata]: Metadatos de geonode:PostesAT_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_postesat_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_postesat_2/datapackage.json`).
