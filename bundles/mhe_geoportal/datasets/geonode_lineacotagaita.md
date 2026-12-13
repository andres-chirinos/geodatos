---
type: "Dataset"
title: "LineaCotagaita"
description: "Capa vectorial geonode:LineaCotagaita de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineacotagaita"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineacotagaita)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineacotagaita/metadata.json"
    title: "Metadatos de geonode:LineaCotagaita en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineacotagaita/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LineaCotagaita"
    alt_label:
      - "geonode:LineaCotagaita"
      - "geodatosbolivia_mhe_geoportal_geonode_lineacotagaita"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineacotagaita/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 126540
      sha256: "01f4d0600f093ef8917b783ce745ffcab6a85f7b4c93b5d42b486fdb73630943"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineacotagaita/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 787826
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineacotagaita/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 159307
      sha256: "b4747dde58342f2a35de370b5dc9443094341f86076ab8f12e5b3ff1e8dfe871"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineacotagaita/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineacotagaita/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineacotagaita/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.224182, -21.20675, -65.36422, -20.40251]
---

# LineaCotagaita

Capa vectorial geonode:LineaCotagaita de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LineaCotagaita`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lineacotagaita`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineacotagaita)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3025
- **Extensión WGS84:** `[-66.224182, -21.20675, -65.36422, -20.40251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineacotagaita/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineacotagaita) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineacotagaita`).
[^metadata]: Metadatos de geonode:LineaCotagaita en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineacotagaita/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineacotagaita/datapackage.json`).
