---
type: "Dataset"
title: "Clientes_d"
description: "Capa vectorial geonode:Clientes_d de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_clientes_d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_d/metadata.json"
    title: "Metadatos de geonode:Clientes_d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Clientes_d"
    alt_label:
      - "geonode:Clientes_d"
      - "geodatosbolivia_mhe_geoportal_geonode_clientes_d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22978823
      sha256: "6d0bbdeee4d496faead7aa5bac2ac6ab3b9c7bacb5e2e7cad8211c19ec0aa759"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 121857922
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4324971
      sha256: "c43f28af3bb0b14556d09402f34dd71ab1cdc1919312a58affb22792bde20f54"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_d/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_d/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.965849, -18.54931, -64.249546, -16.429453]
---

# Clientes_d

Capa vectorial geonode:Clientes_d de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Clientes_d`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_clientes_d`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_d)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 568527
- **Extensión WGS84:** `[-66.965849, -18.54931, -64.249546, -16.429453]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_clientes_d) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_d`).
[^metadata]: Metadatos de geonode:Clientes_d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_d/datapackage.json`).
