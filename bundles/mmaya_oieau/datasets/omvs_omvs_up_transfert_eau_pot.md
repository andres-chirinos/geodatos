---
type: "Dataset"
title: "OMVS_UP_transfert_eau_pot"
description: "Capa vectorial omvs:OMVS_UP_transfert_eau_pot de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_transfert_eau_pot"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_transfert_eau_pot)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_transfert_eau_pot/metadata.json"
    title: "Metadatos de omvs:OMVS_UP_transfert_eau_pot en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_transfert_eau_pot/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_UP_transfert_eau_pot"
    alt_label:
      - "omvs:OMVS_UP_transfert_eau_pot"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_up_transfert_eau_pot"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_transfert_eau_pot/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1785
      sha256: "10282f1a94562fae9689f8041fc9f4a16b9d01a560654e5d4cc082c8dbb21ff1"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_transfert_eau_pot/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 695
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_transfert_eau_pot/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17838
      sha256: "3c4e956426f1f49a805e2659dbda65fd4084ecdea9d2d7891bc511dc636b9c90"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_transfert_eau_pot/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_transfert_eau_pot/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_transfert_eau_pot/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.670562, 14.944119, -15.929822, 17.459686]
---

# OMVS_UP_transfert_eau_pot

Capa vectorial omvs:OMVS_UP_transfert_eau_pot de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_UP_transfert_eau_pot`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_up_transfert_eau_pot`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_transfert_eau_pot)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-16.670562, 14.944119, -15.929822, 17.459686]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_transfert_eau_pot/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_transfert_eau_pot) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_transfert_eau_pot`).
[^metadata]: Metadatos de omvs:OMVS_UP_transfert_eau_pot en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_transfert_eau_pot/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_transfert_eau_pot/datapackage.json`).
