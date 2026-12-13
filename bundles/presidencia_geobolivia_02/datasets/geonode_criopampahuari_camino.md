---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Caminos_ Bolivia"
description: "El mapa muestra los caminos que se hallan en la cuenca del río Pampa Huari. Información obtenida del Viceministerio de Recursos Hídricos y Riego a enero del 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_camino"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_camino)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_camino/metadata.json"
    title: "Metadatos de geonode:criopampahuari_camino en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_camino/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Caminos_ Bolivia"
    alt_label:
      - "geonode:criopampahuari_camino"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_camino"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_camino/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 717551
      sha256: "703dd03ccf5d768cca127d1ff6a263db8178979b08f4aa08ddd798534d260147"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_camino/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2031132
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_camino/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 271175
      sha256: "d2f709a23b76d4577447886516db4c87351a874f2ebfd0c7207523c262f534c3"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_camino/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_camino/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_camino/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.016841, -19.752337, -65.641076, -19.256747]
---

# Plan Director Cuenca Río Pampa Huari - Caminos_ Bolivia

El mapa muestra los caminos que se hallan en la cuenca del río Pampa Huari. Información obtenida del Viceministerio de Recursos Hídricos y Riego a enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_camino`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_camino`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_camino)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3112
- **Extensión WGS84:** `[-66.016841, -19.752337, -65.641076, -19.256747]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_camino/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_camino) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_camino`).
[^metadata]: Metadatos de geonode:criopampahuari_camino en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_camino/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_camino/datapackage.json`).
