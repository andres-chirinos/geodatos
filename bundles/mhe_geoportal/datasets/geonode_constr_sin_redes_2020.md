---
type: "Dataset"
title: "Constr_Sin_redes_2020"
description: "Capa vectorial geonode:Constr_Sin_redes_2020 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_constr_sin_redes_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_constr_sin_redes_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_constr_sin_redes_2020/metadata.json"
    title: "Metadatos de geonode:Constr_Sin_redes_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_constr_sin_redes_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Constr_Sin_redes_2020"
    alt_label:
      - "geonode:Constr_Sin_redes_2020"
      - "geodatosbolivia_mhe_geoportal_geonode_constr_sin_redes_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_constr_sin_redes_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3843095
      sha256: "76a6a15a36a3b8d0637024e2ed07998e7a0c413dae66dcfdea900a97e3008cd4"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_constr_sin_redes_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37326116
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_constr_sin_redes_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1264304
      sha256: "f45372b6d69c9f5cdaf74a79236e326cf5ba8ccac35d2f67f7c92904df4c0b81"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_constr_sin_redes_2020/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_constr_sin_redes_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_constr_sin_redes_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.603472, -22.889306, -57.505694, -9.681528]
---

# Constr_Sin_redes_2020

Capa vectorial geonode:Constr_Sin_redes_2020 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Constr_Sin_redes_2020`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_constr_sin_redes_2020`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_constr_sin_redes_2020)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 105993
- **Extensión WGS84:** `[-69.603472, -22.889306, -57.505694, -9.681528]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_constr_sin_redes_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_constr_sin_redes_2020) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_constr_sin_redes_2020`).
[^metadata]: Metadatos de geonode:Constr_Sin_redes_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_constr_sin_redes_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_constr_sin_redes_2020/datapackage.json`).
