---
type: "Dataset"
title: "OMVS_MO_stations"
description: "Capa vectorial omvs:OMVS_MO_stations de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_mo_stations"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_mo_stations)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_mo_stations/metadata.json"
    title: "Metadatos de omvs:OMVS_MO_stations en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_mo_stations/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_MO_stations"
    alt_label:
      - "omvs:OMVS_MO_stations"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_mo_stations"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_mo_stations/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 92702
      sha256: "95e5fbf2671756b90716605dee3558643e5c0dca5ba1eb19ef9ac6cb37b7e724"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_mo_stations/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2110532
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_mo_stations/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87440
      sha256: "3931acd2457aa0cefcad7b3776dc95d0c4c98fecfdada46b51a7efac8cb229ef"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_mo_stations/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_mo_stations/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_mo_stations/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.978, 10.30513, -6.548, 17.856]
---

# OMVS_MO_stations

Capa vectorial omvs:OMVS_MO_stations de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_MO_stations`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_mo_stations`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_mo_stations)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2533
- **Extensión WGS84:** `[-16.978, 10.30513, -6.548, 17.856]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_mo_stations/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_mo_stations) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_mo_stations`).
[^metadata]: Metadatos de omvs:OMVS_MO_stations en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_mo_stations/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_mo_stations/datapackage.json`).
