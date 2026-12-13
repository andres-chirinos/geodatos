---
type: "Dataset"
title: "Edicion_Comunidades_2017"
description: "Capa vectorial geonode:Edicion_Comunidades_2017 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_edicion_comunidades_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_edicion_comunidades_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_edicion_comunidades_2017/metadata.json"
    title: "Metadatos de geonode:Edicion_Comunidades_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_edicion_comunidades_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Edicion_Comunidades_2017"
    alt_label:
      - "geonode:Edicion_Comunidades_2017"
      - "geodatosbolivia_mhe_geoportal_geonode_edicion_comunidades_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_edicion_comunidades_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1236668
      sha256: "49eb284ef2dad847b1c1a816ebef9bf9318d9adbc5e5cd27975006b7d8c30b48"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_edicion_comunidades_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8435835
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_edicion_comunidades_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 387056
      sha256: "6b765bbb324ee7eb4633df5ab3bec4bc428bf48d5ba863e7196a0df784a99ed0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_edicion_comunidades_2017/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_edicion_comunidades_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_edicion_comunidades_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Edicion_Comunidades_2017

Capa vectorial geonode:Edicion_Comunidades_2017 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Edicion_Comunidades_2017`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_edicion_comunidades_2017`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_edicion_comunidades_2017)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22395
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_edicion_comunidades_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_edicion_comunidades_2017) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_edicion_comunidades_2017`).
[^metadata]: Metadatos de geonode:Edicion_Comunidades_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_edicion_comunidades_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_edicion_comunidades_2017/datapackage.json`).
