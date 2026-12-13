---
type: "Dataset"
title: "Amenaza de vientos en la Cuenca Coroico"
description: "El mapa muestra la Amenaza de vientos en la Cuenca Coroico. Este mapa representa la distribución de la amenaza por vientos en diferentes áreas de la cuenca del Río Coroico, Los municipios con mayor probabilidad de estar en una amenaza muy, son los municipios que se encuentran en las zonas de color…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de vientos en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 515879
      sha256: "dc9a28dad1cffe852e7f23f782f076a809b6d450289737b5c24858cc2fc7e4d9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2827918
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 383191
      sha256: "15d8f82451d280a2a6ef9c87afff8327249afb7812d91f95460710d8f2b06a5f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.539986, -16.418763, -67.229152, -15.100483]
---

# Amenaza de vientos en la Cuenca Coroico

El mapa muestra la Amenaza de vientos en la Cuenca Coroico. Este mapa representa la distribución de la amenaza por vientos en diferentes áreas de la cuenca del Río Coroico, Los municipios con mayor probabilidad de estar en una amenaza muy, son los municipios que se encuentran en las zonas de color rojo como ser el municipio de: Coripata 25%, Teoponte 20%, La Paz 28% y Guanay 18%, lo que indica una alta susceptibilidad en estas regiones. Por el contrario, los municipios como Teoponte 40%, Caranavi 13%, Coripata 19% y Coroico 18% que presentan menores niveles de amenaza

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4602
- **Extensión WGS84:** `[-68.539986, -16.418763, -67.229152, -15.100483]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_vientos_en_la_cuenca_coroico_xhn3l/datapackage.json`).
