---
type: "Dataset"
title: "MunicipiosPEVD"
description: "Capa vectorial geonode:MunicipiosPEVD de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_municipiospevd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_municipiospevd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipiospevd/metadata.json"
    title: "Metadatos de geonode:MunicipiosPEVD en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipiospevd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MunicipiosPEVD"
    alt_label:
      - "geonode:MunicipiosPEVD"
      - "geodatosbolivia_mhe_geoportal_geonode_municipiospevd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_municipiospevd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2718775
      sha256: "6e26cad07d7e64b287e6a94ccae95f3febb35a735deb9ddbac6a36a39168c3b8"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_municipiospevd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6621738
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_municipiospevd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 371049
      sha256: "b2f7420f71e7f18146209919251777081012363bc5f3847b71de3742a66d1af8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipiospevd/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipiospevd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipiospevd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -21.930294, -57.940775, -9.669633]
---

# MunicipiosPEVD

Capa vectorial geonode:MunicipiosPEVD de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MunicipiosPEVD`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_municipiospevd`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_municipiospevd)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 88
- **Extensión WGS84:** `[-69.644827, -21.930294, -57.940775, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipiospevd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_municipiospevd) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_municipiospevd`).
[^metadata]: Metadatos de geonode:MunicipiosPEVD en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipiospevd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipiospevd/datapackage.json`).
